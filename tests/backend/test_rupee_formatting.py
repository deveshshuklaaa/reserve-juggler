import pytest

from app.services.accounting import rupees


@pytest.mark.parametrize("paise, text", [
    (0, "₹0.00"), (5, "₹0.05"), (99_999, "₹999.99"), (100_000, "₹1,000.00"),
    (10_000_000, "₹1,00,000.00"), (2_000_000_000, "₹2,00,00,000.00"), (-12_345_678, "-₹1,23,456.78"),
])
def test_paise_are_shown_as_rupees_with_indian_grouping(paise, text):
    assert rupees(paise) == text
