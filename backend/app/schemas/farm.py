
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class FarmCreate(BaseModel):
    name: str
    location: str
    district: str
    total_area: float
    area_unit: str = "acre"
    description: str | None = None


class FarmResponse(BaseModel):
    id: int
    name: str
    location: str
    district: str
    total_area: float
    area_unit: str
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
