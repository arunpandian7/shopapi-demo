import pytest
from app.discount import calculate_discount, apply_promo, TAX_RATE


class TestCalculateDiscount:
    """Tests for calculate_discount() — discount must be applied on (subtotal + tax)."""

    # --- Core fix: orders above ₹5000 ---

    def test_discount_on_order_above_5000(self):
        """SHOP-1 repro: ₹6000 subtotal with 10% coupon."""
        result = calculate_discount(6000, 10)
        assert result["tax"] == 1080.0          # 6000 * 0.18
        assert result["discount"] == 708.0      # 7080 * 0.10
        assert result["total"] == 6372.0        # 7080 - 708

    def test_discount_on_order_exactly_5000(self):
        result = calculate_discount(5000, 10)
        tax = 5000 * TAX_RATE                   # 900
        taxed = 5000 + tax                      # 5900
        assert result["tax"] == tax
        assert result["discount"] == taxed * 0.10
        assert result["total"] == taxed * 0.90

    def test_discount_on_large_order(self):
        result = calculate_discount(50000, 20)
        taxed = 50000 * (1 + TAX_RATE)          # 59000
        assert result["discount"] == taxed * 0.20
        assert result["total"] == taxed * 0.80

    # --- Orders under ₹5000 (preserve existing behaviour) ---

    def test_discount_on_order_below_5000(self):
        result = calculate_discount(2000, 10)
        taxed = 2000 * (1 + TAX_RATE)           # 2360
        assert result["discount"] == 236.0
        assert result["total"] == 2124.0

    def test_small_order(self):
        result = calculate_discount(100, 15)
        taxed = 100 * (1 + TAX_RATE)            # 118
        assert result["discount"] == 17.7
        assert result["total"] == 100.3

    # --- Edge cases ---

    def test_zero_coupon(self):
        result = calculate_discount(3000, 0)
        assert result["discount"] == 0.0
        assert result["total"] == 3000 * (1 + TAX_RATE)

    def test_100_percent_coupon(self):
        result = calculate_discount(1000, 100)
        assert result["discount"] == 1000 * (1 + TAX_RATE)
        assert result["total"] == 0.0

    def test_zero_subtotal(self):
        result = calculate_discount(0, 10)
        assert result["discount"] == 0.0
        assert result["tax"] == 0.0
        assert result["total"] == 0.0

    def test_fractional_subtotal(self):
        result = calculate_discount(1999.99, 10)
        taxed = 1999.99 * (1 + TAX_RATE)
        assert result["discount"] == round(taxed * 0.10, 2)
        assert result["total"] == round(taxed * 0.90, 2)

    def test_fractional_coupon(self):
        result = calculate_discount(5000, 7.5)
        taxed = 5000 * (1 + TAX_RATE)           # 5900
        assert result["discount"] == round(taxed * 0.075, 2)
        assert result["total"] == round(taxed * 0.925, 2)

    # --- Return structure ---

    def test_return_keys(self):
        result = calculate_discount(1000, 10)
        assert set(result.keys()) == {"subtotal", "discount", "tax", "total"}

    def test_subtotal_unchanged(self):
        result = calculate_discount(4500, 20)
        assert result["subtotal"] == 4500

    def test_values_are_rounded(self):
        result = calculate_discount(3333, 7)
        assert result["discount"] == round(result["discount"], 2)
        assert result["tax"] == round(result["tax"], 2)
        assert result["total"] == round(result["total"], 2)


class TestApplyPromo:
    """Tests for apply_promo() — delegates to calculate_discount via promo lookup."""

    def test_save10(self):
        result = apply_promo(6000, "SAVE10")
        assert result["discount"] == 708.0

    def test_save20(self):
        result = apply_promo(6000, "SAVE20")
        taxed = 6000 * (1 + TAX_RATE)
        assert result["discount"] == round(taxed * 0.20, 2)

    def test_welcome15(self):
        result = apply_promo(6000, "WELCOME15")
        taxed = 6000 * (1 + TAX_RATE)
        assert result["discount"] == round(taxed * 0.15, 2)

    def test_unknown_promo_gives_zero_discount(self):
        result = apply_promo(6000, "INVALID")
        assert result["discount"] == 0.0
        assert result["total"] == 6000 * (1 + TAX_RATE)

    def test_empty_string_promo(self):
        result = apply_promo(6000, "")
        assert result["discount"] == 0.0
