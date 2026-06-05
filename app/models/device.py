from pydantic import BaseModel

class Device(BaseModel):
    hostname: str
    os: str
    current_version: str
    security_agent_installed: bool
    uptime_hours: int