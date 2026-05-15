import sys
import asyncio
from sqlalchemy import select
from tasks.broker import broker
from core.database import async_session, engine
from models.scripts import ScriptRegistry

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
        return {"status": "error", "message": str(e)}
    

@broker.on_event("shutdown")
async def shutdown_event():
    print("[WORKER] Closing DB connection pool...")
    await engine.dispose()