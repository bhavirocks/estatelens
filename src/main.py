from fastapi import FastAPI
from src.core.database import Base, engine
from src.listings.router import router as listings_router

# Create database tables automatically on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Real Estate Listing Fraud Detection API",
    version="1.0.0",
    description="API to detect duplicate photos, pricing anomalies, and scam text in real estate listings.",
)

app.include_router(listings_router, prefix="/api/v1")


@app.get("/")
def root_health_check():
  return {"status": "online", "system": "Fraud Detection Engine active"}