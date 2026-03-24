"""
ShopAPI — Discount Calculator
BUG: Discount is applied before tax instead of after.
This causes ~₹50 overcharge on orders above ₹5000.
"""

TAX_RATE = 0.18

def calculate_discount(subtotal: float, coupon_pct: float) -> dict:
    # BUG: discount applied before tax — should be applied on (subtotal + tax)
    discount = subtotal * (coupon_pct / 100)
    subtotal_after_discount = subtotal - discount
    tax = subtotal_after_discount * TAX_RATE
    total = subtotal_after_discount + tax
    return {
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": round(total, 2)
    }

def apply_promo(order_total: float, promo_code: str) -> float:
    # BUG: no input validation — accepts empty string and None
    promos = {"SAVE10": 10, "SAVE20": 20, "WELCOME15": 15}
    pct = promos.get(promo_code, 0)
    return calculate_discount(order_total, pct)
