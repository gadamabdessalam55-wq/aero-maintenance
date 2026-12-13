from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class WorkOrderBase(BaseModel):
    asset_id: int
    title: str = Field(min_length=1, max_length=200)
    priority: str = "medium"
    status: str = "open"


class WorkOrderCreate(WorkOrderBase):
    pass


class WorkOrderUpdate(BaseModel):
    asset_id: int | None = None
    title: str | None = Field(default=None, min_length=1, max_length=200)
    priority: str | None = None
    status: str | None = None
    closed_at: datetime | None = None
    root_cause: str | None = None
    notes: str | None = None


class WorkOrderResponse(WorkOrderBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    opened_at: datetime
    closed_at: datetime | None = None
    root_cause: str | None = None
    notes: str | None = None
