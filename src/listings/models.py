from sqlalchemy import Column, Float, String, Text
from src.core.database import Base


class ListingModel(Base):
  __tablename__ = "listings"

  listing_id = Column(String, primary_key=True, index=True)
  title = Column(String, nullable=False)
  description = Column(Text, nullable=False)
  price = Column(Float, nullable=False)
  area_sqft = Column(Float, nullable=False)
  risk_score = Column(Float, nullable=False)
  risk_level = Column(String, nullable=False)