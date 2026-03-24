from pydantic import BaseModel
from typing import Optional

class DiscountResult(BaseModel):
    subtotal: float
    discount: float
    tax: float
    total: float

class PromoResult(BaseModel):
    valid: bool
    discount_pct: Optional[int] = None
    error: Optional[str] = None
