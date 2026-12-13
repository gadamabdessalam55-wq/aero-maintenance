from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.asset import Asset
from app.models.work_order import WorkOrder
from app.schemas.work_order import WorkOrderCreate, WorkOrderResponse, WorkOrderUpdate

router = APIRouter(prefix="/work-orders", tags=["work-orders"])


@router.get("", response_model=list[WorkOrderResponse])
def list_work_orders(
    db: Session = Depends(get_db),
    asset_id: int | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    priority: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
) -> list[WorkOrder]:
    stmt = select(WorkOrder)
    if asset_id is not None:
        stmt = stmt.where(WorkOrder.asset_id == asset_id)
    if status_filter is not None:
        stmt = stmt.where(WorkOrder.status == status_filter)
    if priority is not None:
        stmt = stmt.where(WorkOrder.priority == priority)
    return list(db.scalars(stmt.order_by(WorkOrder.id).offset(skip).limit(limit)).all())


@router.get("/{work_order_id}", response_model=WorkOrderResponse)
def get_work_order(work_order_id: int, db: Session = Depends(get_db)) -> WorkOrder:
    work_order = db.get(WorkOrder, work_order_id)
    if work_order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Work order not found")
    return work_order


@router.post("", response_model=WorkOrderResponse, status_code=status.HTTP_201_CREATED)
def create_work_order(payload: WorkOrderCreate, db: Session = Depends(get_db)) -> WorkOrder:
    if db.get(Asset, payload.asset_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Asset not found")

    work_order = WorkOrder(**payload.model_dump())
    db.add(work_order)
    db.commit()
    db.refresh(work_order)
    return work_order


@router.patch("/{work_order_id}", response_model=WorkOrderResponse)
def update_work_order(
    work_order_id: int, payload: WorkOrderUpdate, db: Session = Depends(get_db)
) -> WorkOrder:
    work_order = db.get(WorkOrder, work_order_id)
    if work_order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Work order not found")

    changes = payload.model_dump(exclude_unset=True)
    if "asset_id" in changes and db.get(Asset, changes["asset_id"]) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Asset not found")

    for field, value in changes.items():
        setattr(work_order, field, value)
    db.commit()
    db.refresh(work_order)
    return work_order
