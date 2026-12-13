from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.asset import Asset
from app.models.sensor_reading import SensorReading
from app.schemas.sensor_reading import SensorReadingCreate, SensorReadingResponse

router = APIRouter(prefix="/sensor-readings", tags=["sensor-readings"])


@router.post("", response_model=SensorReadingResponse, status_code=status.HTTP_201_CREATED)
def create_sensor_reading(
    payload: SensorReadingCreate, db: Session = Depends(get_db)
) -> SensorReading:
    if db.get(Asset, payload.asset_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Asset not found")

    data = payload.model_dump()
    recorded_at = data.pop("recorded_at", None)
    reading = SensorReading(**data)
    if recorded_at is not None:
        reading.recorded_at = recorded_at

    db.add(reading)
    db.commit()
    db.refresh(reading)
    return reading


@router.get("", response_model=list[SensorReadingResponse])
def list_sensor_readings(
    db: Session = Depends(get_db),
    asset_id: int | None = None,
    metric_name: str | None = None,
    recorded_after: datetime | None = None,
    recorded_before: datetime | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
) -> list[SensorReading]:
    stmt = select(SensorReading)
    if asset_id is not None:
        stmt = stmt.where(SensorReading.asset_id == asset_id)
    if metric_name is not None:
        stmt = stmt.where(SensorReading.metric_name == metric_name)
    if recorded_after is not None:
        stmt = stmt.where(SensorReading.recorded_at >= recorded_after)
    if recorded_before is not None:
        stmt = stmt.where(SensorReading.recorded_at <= recorded_before)

    return list(
        db.scalars(
            stmt.order_by(SensorReading.recorded_at, SensorReading.id)
            .offset(skip)
            .limit(limit)
        ).all()
    )
