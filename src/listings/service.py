from io import BytesIO
import imagehash
from PIL import Image
import requests


class FraudDetectionService:

  @staticmethod
  def compute_image_hash(image_url: str) -> str:
    try:
      response = requests.get(str(image_url), timeout=5)
      img = Image.open(BytesIO(response.content))
      return str(imagehash.average_hash(img))
    except Exception:
      return "error_loading_image"

  @classmethod
  def analyze_listing(cls, data) -> dict:
    flags = []
    risk_score = 0.0

    # 1. Price Anomaly Rule (e.g., abnormally low price per sqft)
    estimated_market_price_per_sqft = 300.0
    actual_price_per_sqft = data.price / max(data.area_sqft, 1.0)

    if actual_price_per_sqft < (estimated_market_price_per_sqft * 0.5):
      flags.append("Extreme Price Deviation: Listed significantly below market")
      risk_score += 0.4

    # 2. Suspicious Scam Keyword Detection
    scam_keywords = ["wire transfer", "western union", "missionary", "ebay pay"]
    for keyword in scam_keywords:
      if keyword in data.description.lower():
        flags.append(f"Suspicious keyword detected: '{keyword}'")
        risk_score += 0.5

    # 3. Process Images
    for url in data.image_urls:
      cls.compute_image_hash(url)

    # Risk Tier Categorization
    risk_level = (
        "High"
        if risk_score >= 0.6
        else "Medium" if risk_score >= 0.3 else "Low"
    )

    return {
        "listing_id": data.listing_id,
        "risk_score": round(min(risk_score, 1.0), 2),
        "risk_level": risk_level,
        "triggered_flags": flags,
    }