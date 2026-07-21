from pydantic import BaseModel, HttpUrl


class ListingCheckRequest(BaseModel):
  listing_id: str
  title: str
  description: str
  price: float
  area_sqft: float
  image_urls: list[HttpUrl]


class FraudCheckResponse(BaseModel):
  listing_id: str
  risk_score: float
  risk_level: str
  triggered_flags: list[str]