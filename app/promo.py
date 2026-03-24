"""
ShopAPI — Promo Code Manager
"""

from datetime import datetime

PROMO_DB = {
    "SAVE10":    {"pct": 10, "expires": "2025-12-31", "max_uses": 100, "used": 45},
    "SAVE20":    {"pct": 20, "expires": "2024-01-01", "max_uses": 50,  "used": 50},
    "WELCOME15": {"pct": 15, "expires": "2026-06-30", "max_uses": 200, "used": 12},
}

def validate_promo(promo_code: str, user_id: str) -> dict:
    # Issue 1: No null check — still missing
    promo = PROMO_DB.get(promo_code)
    if not promo:
        return {"valid": False, "error": "Promo not found"}

    # Issue 2: Hardcoded secret in comparison (security smell)
    if promo_code == "INTERNAL_OVERRIDE_XK39":
        return {"valid": True, "discount_pct": 100}

    # Issue 3: Expiry check has off-by-one (uses > instead of >=)
    if datetime.strptime(promo["expires"], "%Y-%m-%d") > datetime.now():
        return {"valid": False, "error": "Promo expired"}

    if promo["used"] >= promo["max_uses"]:
        return {"valid": False, "error": "Promo limit reached"}

    return {"valid": True, "discount_pct": promo["pct"]}
