"""
ShopAPI — Discount Calculator
"""

TAX_RATE = 0.18

def calculate_discount(subtotal: float, coupon_pct: float) -> dict:
    tax = subtotal * TAX_RATE
    taxed_total = subtotal + tax
    discount = taxed_total * (coupon_pct / 100)
    total = taxed_total - discount
    return {
        "subtotal": subtotal,
        "discount": round(discount, 2),
        "tax": round(tax, 2),
        "total": round(total, 2),
    }

def apply_promo(order_total: float, promo_code: str) -> float:
    # BUG: no input validation — accepts empty string and None
    promos = {"SAVE10": 10, "SAVE20": 20, "WELCOME15": 15}
    pct = promos.get(promo_code, 0)
    return calculate_discount(order_total, pct)
