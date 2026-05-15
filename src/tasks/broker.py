from taskiq_redis import RedisStreamBroker, ListRedisScheduleSource
from taskiq_sqlalchemy import SQLAlchemyResultBackend
from taskiq import TaskiqScheduler
from core.config import settings

result_backend = SQLAlchemyResultBackend(settings.DB_URL)
broker = RedisStreamBroker(settings.REDIS_URL).with_result_backend(result_backend)

schedule_source = ListRedisScheduleSource(settings.REDIS_URL, prefix="myapp-schedules")
scheduler = TaskiqScheduler(broker, sources=[schedule_source])