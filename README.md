# Aero Industrial Maintenance System

Backend MVP built with FastAPI, SQLAlchemy 2.0, Pydantic v2, and SQLite for tracking assets, work orders, and sensor readings.

## Endpoints
- GET /health
- GET /assets, POST /assets, GET /assets/{asset_id}, PATCH /assets/{asset_id}
- GET /work-orders, POST /work-orders, GET /work-orders/{work_order_id}, PATCH /work-orders/{work_order_id}
- POST /sensor-readings, GET /sensor-readings
