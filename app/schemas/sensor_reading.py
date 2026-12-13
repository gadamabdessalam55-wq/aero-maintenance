from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SensorReadingBase(BaseModel):
    asset_id: int
    metric_name: str = Field(min_length=1, max_length=100)
    value: float
    unit: str | None = None


class SensorReadingCreate(SensorReadingBase):
    recorded_at: datetime | None = None


class SensorReadingResponse(SensorReadingBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    recorded_at: datetime
