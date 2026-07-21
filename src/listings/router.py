from fastapi import APIRouter, HTTPException
from src.listings.schemas import FraudCheckResponse, ListingCheckRequest
from src.listings.service import FraudDetectionService

router = APIRouter(prefix="/listings", tags=["Listings"])


@router.post("/check", response_model=FraudCheckResponse)
def check_listing_fraud(payload: ListingCheckRequest):
  try:
    result = FraudDetectionService.analyze_listing(payload)
    return result
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))