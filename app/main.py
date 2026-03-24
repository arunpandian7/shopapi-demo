from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.discount import calculate_discount, apply_promo
from app.promo import validate_promo

app = FastAPI(title="ShopAPI Demo", version="1.0.0")

class OrderRequest(BaseModel):
    subtotal: float
    coupon_pct: float = 0

class PromoRequest(BaseModel):
    order_total: float
    promo_code: str
    user_id: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/calculate-discount")
def discount_endpoint(order: OrderRequest):
    return calculate_discount(order.subtotal, order.coupon_pct)

@app.post("/apply-promo")
def promo_endpoint(req: PromoRequest):
    return apply_promo(req.order_total, req.promo_code)
