import pytest
from src.finance import dcf_enterprise_value, financial_ratios


def test_financial_ratios():
    result = financial_ratios(1000, 400, 500, 250, 300, 700)
    assert result["gross_margin"] == pytest.approx(0.4)
    assert result["current_ratio"] == pytest.approx(2.0)
    assert result["debt_to_equity"] == pytest.approx(300 / 700)


def test_dcf_returns_positive_value():
    result = dcf_enterprise_value([100, 110, 120], 0.12, 0.04)
    assert result > 0


def test_dcf_rejects_invalid_rates():
    with pytest.raises(ValueError):
        dcf_enterprise_value([100, 110], 0.04, 0.05)
