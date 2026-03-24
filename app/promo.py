"""
ShopAPI — Promo Code Manager
TODO: validate_promo() is incomplete — used in Copilot demo
"""

from datetime import datetime

PROMO_DB = {
    "SAVE10":    {"pct": 10, "expires": "2025-12-31", "max_uses": 100, "used": 45},
    "SAVE20":    {"pct": 20, "expires": "2024-01-01", "max_uses": 50,  "used": 50},
    "WELCOME15": {"pct": 15, "expires": "2026-06-30", "max_uses": 200, "used": 12},
}

def validate_promo(promo_code: str, user_id: str) -> dict:
    # TODO: check if promo_code is None or empty string → return error
    # TODO: check if promo exists in PROMO_DB → return error if not
    # TODO: check if promo has expired → return error
    # TODO: check if max_uses reached → return error
    # TODO: check if this user_id has already used this promo → return error
    # If all checks pass → return {"valid": True, "discount_pct": pct}
    pass
