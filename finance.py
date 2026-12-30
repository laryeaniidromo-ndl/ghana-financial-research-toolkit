from typing import Iterable


def financial_ratios(
    revenue: float,
    gross_profit: float,
    current_assets: float,
    current_liabilities: float,
    total_debt: float,
    total_equity: float,
) -> dict[str, float]:
    """Return selected financial ratios, validating denominator inputs."""
    if revenue <= 0:
        raise ValueError("Revenue must be greater than zero.")
    if current_liabilities <= 0:
        raise ValueError("Current liabilities must be greater than zero.")
    if total_equity <= 0:
        raise ValueError("Total equity must be greater than zero.")

    return {
        "gross_margin": gross_profit / revenue,
        "current_ratio": current_assets / current_liabilities,
        "debt_to_equity": total_debt / total_equity,
    }


def dcf_enterprise_value(
    free_cash_flows: Iterable[float],
    discount_rate: float,
    terminal_growth_rate: float,
) -> float:
    """Estimate enterprise value from explicit FCFs and a Gordon-growth terminal value."""
    cash_flows = list(free_cash_flows)
    if not cash_flows:
        raise ValueError("At least one free cash flow forecast is required.")
    if discount_rate <= 0:
        raise ValueError("Discount rate must be greater than zero.")
    if terminal_growth_rate < 0:
        raise ValueError("Terminal growth rate cannot be negative.")
    if discount_rate <= terminal_growth_rate:
        raise ValueError("Discount rate must be greater than terminal growth rate.")

    present_value = sum(
        cash_flow / ((1 + discount_rate) ** year)
        for year, cash_flow in enumerate(cash_flows, start=1)
    )
    terminal_value = (
        cash_flows[-1] * (1 + terminal_growth_rate)
        / (discount_rate - terminal_growth_rate)
    )
    present_value_terminal = terminal_value / ((1 + discount_rate) ** len(cash_flows))
    return present_value + present_value_terminal
