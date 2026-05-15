import sys
import asyncio
from sqlalchemy import select
from tasks.broker import broker
from core.database import async_session, engine
from models.scripts import ScriptRegistry
from core.email_utils import send_error_email

@broker.task
async def execute_db_script(script_name: str, params: dict):
    async with async_session() as session:
        result = await session.execute(
            select(ScriptRegistry.code).where(ScriptRegistry.name == script_name)
        )
        script_content = result.scalar_one_or_none()

        if not script_content:
            return {"status": "error", "message": f"Script '{script_name}' not found"}

    cmd = [sys.executable, "-"]
    for key, val in params.items():
        cmd.extend([f"--{key}", str(val)])

    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        stdout, stderr = await proc.communicate(input=script_content.encode())
        return {
            "status": "success" if proc.returncode == 0 else "failed",
            "output": stdout.decode().strip(),
            "error": stderr.decode().strip(),
        }
    except Exception as e:
        error_msg = f"Task Execution Error: {str(e)}"
        await send_error_email(
            subject=f"System Error: {script_name}",
            body=f"An exception occurred while trying to run {script_name}:\n\n{error_msg}",
        )
        return {"status": "error", "message": error_msg}

@broker.on_event("shutdown")
async def shutdown_event():
    print("[WORKER] Closing DB connection pool...")
    await engine.dispose()
