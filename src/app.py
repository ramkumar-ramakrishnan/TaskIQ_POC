from fastapi import FastAPI
from contextlib import asynccontextmanager
from api.endpoints import router
from core.database import engine, Base
from tasks.broker import broker, schedule_source, result_backend

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    await result_backend.startup()
    await broker.startup()
    await schedule_source.startup()
    yield
    await schedule_source.shutdown()
    await broker.shutdown()

app = FastAPI(lifespan=lifespan)
app.include_router(router)