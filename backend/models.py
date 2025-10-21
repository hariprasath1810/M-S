from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class SalesRecord(BaseModel):
    date: date
    sku_id: str
    store_id: str
    price: float
    units: int
    revenue: float
    promo_flag: bool
    stock_on_hand: int

class SKURecord(BaseModel):
    sku_id: str
    name: str
    category: str
    cost: float
    shelf_life_days: Optional[int] = None

class CompetitorRecord(BaseModel):
    retailer: str
    comp_sku_text: str
    comp_price: float

class WeatherRecord(BaseModel):
    temp: float
    rain_mm: float
    event_flag: bool

class Recommendation(BaseModel):
    sku_id: str
    store_id: str
    recommended_price: float
    reasoning: str
    confidence: float

class MarkdownRecommendation(BaseModel):
    sku_id: str
    store_id: str
    markdown_percentage: float
    reasoning: str
    confidence: float

class Reflection(BaseModel):
    decision: str
    new_price: Optional[float] = None
    reasoning: str
    confidence: float
