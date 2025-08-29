# app/main.py
from fastapi import FastAPI
from app.databases import Base, engine
from app.routes import auth_routes, payment_routes, barcode_routes  # adjust imports if you have them

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Personal Payment QR App")

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(payment_routes.router, prefix="/payment", tags=["Payment"])
app.include_router(barcode_routes.router, prefix="/barcode", tags=["Barcode"])

