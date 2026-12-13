from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AssetBase(BaseModel):
    code: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=1, max_length=200)
    category: str | None = None
    location: str | None = None
    criticality: str | None = None
    status: str = "active"


class AssetCreate(AssetBase):
    pass


class AssetUpdate(BaseModel):
    code: str | None = Field(default=None, min_length=1, max_length=50)
    name: str | None = Field(default=None, min_length=1, max_length=200)
    category: str | None = None
    location: str | None = None
    criticality: str | None = None
    status: str | None = None
    last_maintenance_at: datetime | None = None
    next_maintenance_at: datetime | None = None


class AssetResponse(AssetBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    last_maintenance_at: datetime | None = None
    next_maintenance_at: datetime | None = None
    created_at: datetime
