import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from models.scripts import ScriptRegistry
from tasks.workers import execute_db_script
from tasks.broker import schedule_source
from pydantic import BaseModel
from typing import Dict

router = APIRouter()

class ScriptRequest(BaseModel): params: Dict[str, str]
class ScheduleRequest(BaseModel): params: Dict[str, str]; cron: str
class RegisterRequest(BaseModel): name: str; code: str

@router.post("/scripts/register")
async def register_script(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    new_script = ScriptRegistry(name=req.name, code=req.code)
    await db.merge(new_script)
    await db.commit()
    return {"status": "registered", "name": req.name}

@router.post("/run/{script_name}")
async def run_script(script_name: str, request: ScriptRequest):
    job = await execute_db_script.kiq(script_name, request.params)
    result = await job.wait_result()
    return result.return_value

@router.post("/schedule/{script_name}")
async def schedule_script(script_name: str, request: ScheduleRequest):
    schedule = await execute_db_script.schedule_by_cron(
        schedule_source, request.cron, script_name, request.params,
    )
    return {"status": "scheduled", "id": schedule.schedule_id}

@router.post("/schedule-test/{script_name}")
async def schedule_test(script_name: str, request: ScheduleRequest):
    schedule = await execute_db_script.schedule_by_interval(
        schedule_source,
        datetime.timedelta(seconds=5),
        script_name,
        request.params,
    )
    return {"status": "testing_interval", "id": schedule.schedule_id}