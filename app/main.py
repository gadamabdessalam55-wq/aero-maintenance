from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import assets, health, sensor_readings, work_orders
from app.db.session import engine
from app.models import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Aero Industrial Maintenance System",
    version="0.1.0",
    description="Week 1 foundation: assets, work orders, and sensor readings.",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(assets.router)
app.include_router(work_orders.router)
app.include_router(sensor_readings.router)
