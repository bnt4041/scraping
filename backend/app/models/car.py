from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from datetime import datetime
from app.database import Base

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    brand = Column(String, index=True)
    model = Column(String, index=True)
    year = Column(Integer)
    price = Column(Float)
    mileage = Column(Integer)  # km
    fuel_type = Column(String)
    transmission = Column(String)
    url = Column(String, unique=True, index=True)
    scraped_at = Column(DateTime, default=datetime.utcnow)

    # Added by LLM analysis
    market_sentiment = Column(String, nullable=True)     # "overpriced", "fair", "bargain"
    ai_estimated_value = Column(Float, nullable=True)    
    features_extracted = Column(Text, nullable=True)     # JSON string of features
