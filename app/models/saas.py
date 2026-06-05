from pydantic import BaseModel

class SaaSApp(BaseModel):
    name: str
    owner: str
    monthly_cost: float
    active_users: int
    license_count: int