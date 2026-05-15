from sqlalchemy import Column, String, Text
from core.database import Base

class ScriptRegistry(Base):
    __tablename__ = "script_registry"
    name = Column(String(255), primary_key=True)
    code = Column(Text, nullable=False)