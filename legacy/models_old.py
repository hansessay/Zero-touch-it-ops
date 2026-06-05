from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Device(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hostname: str
    os: str
    encryption_enabled: bool
    antivirus_running: bool
    patch_level: str
    created_at: datetime = Field(default_factory=datetime.utcnow)