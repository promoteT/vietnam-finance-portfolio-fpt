"""
First-pass simplified DCF model for the FPT Valuation & Investment Research project.

This script is intentionally simple. It is a portfolio learning model, not a
final valuation. It uses existing historical data and first-pass assumptions
only; it does not fabricate historical data.

Run from the project root:
    python 01_fpt_valuation/notebooks/dcf_model.py
"""

from pathlib import Path

import pandas as pd


FINANCIAL_INPUT = Path("01_fpt_valuation/data/financial_statements_fpt.csv")
ASSUMPTIONS_INPUT = Path("01_fpt_valuation/data/assumptions_fpt.csv")
OUTPUT_FILE = Path("01_fpt_valuation/output/dcf_model_output.csv")
SENSITIVITY_OUTPUT_FILE = Path("01_fpt_valuation/output/dcf_sensitivity_output.csv")

REQUIRED_FINANCIAL_COLUMNS = [
    "year",
    "revenue",
    "operating_profit",
    "free_cash_flow",
    "total_debt",
    "cash",
]

REQUIRED_ASSUMPTIONS = [
    "forecast_start_year",
    "forecast_end_year",
    "revenue_growth_base",
    "operating_margin_base",
    "tax_rate",
    "capex_as_pct_revenue",
    "terminal_growth_rate",
    "discount_rate_low",
    "discount_rate_base",
    "discount_rate_high",
]

TEMPORARY_TAX_RATE = 0.20


def load_csv(file_path: Path) -> pd.DataFrame:
    """Load a CSV file with a clear missing-file error."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {file_path}\n"
            "Run this script from the project root and confirm the input exists."
        )
    return pd.read_csv(file_path)


def validate_columns(data: pd.DataFrame, required_columns: list[str], file_path: Path) -> None:
    """Validate that the expected columns are present."""
    missing_columns = [column for column in required_columns if column not in data.columns]
    if missing_columns:
        raise ValueError(
            f"{file_path} is missing required column(s): {', '.join(missing_columns)}"
        )


def load_assumptions(file_path: Path) -> dict[str, str]:
    """Load assumptions into a dictionary keyed by assumption name."""
    assumptions = load_csv(file_path)
    validate_columns(assumptions, ["assumption", "value"], file_path)

    assumption_map = dict(zip(assumptions["assumption"], assumptions["value"]))
    missing_assumptions = [
        assumption for assumption in REQUIRED_ASSUMPTIONS if assumption not in assumption_map
    ]
    if missing_assumptions:
        raise ValueError(
            "Missing required assumption(s): " f"{', '.join(missing_assumptions)}"
        )

    return assumption_map


def parse_year(value: str, assumption_name: str) -> int:
    """Parse a year assumption."""
    try:
        return int(value)
    except ValueError as error:
        raise ValueError(f"{assumption_name} must be a valid year, got {value}.") from error


def parse_percent(value: str, assumption_name: str) -> float:
    """Parse a percentage assumption such as 12% into 0.12."""
    if pd.isna(value):
        raise ValueError(f"{assumption_name} is blank.")

    text = str(value).strip()
    if text.upper() == "TBD":
        raise ValueError(f"{assumption_name} is TBD.")

    if text.endswith("%"):
        return float(text.rstrip("%")) / 100

    numeric_value = float(text)
    if numeric_value > 1:
        return numeric_value / 100
    return numeric_value


def get_tax_rate(assumptions: dict[str, str]) -> tuple[float, str]:
    """Use the tax assumption or a clearly flagged temporary placeholder."""
    value = str(assumptions["tax_rate"]).strip()
    if value.upper() == "TBD":
        return TEMPORARY_TAX_RATE, "Temporary 20% tax rate used because tax_rate is TBD."

    return parse_percent(value, "tax_rate"), "Tax rate loaded from assumptions_fpt.csv."


def prepare_financial_data(financial_data: pd.DataFrame) -> pd.DataFrame:
    """Clean financial data and sort by year."""
    validate_columns(financial_data, REQUIRED_FINANCIAL_COLUMNS, FINANCIAL_INPUT)
    financial_data = financial_data.copy()

    for column in REQUIRED_FINANCIAL_COLUMNS:
        financial_data[column] = pd.to_numeric(financial_data[column], errors="coerce")

    if financial_data[REQUIRED_FINANCIAL_COLUMNS].isna().any().any():
        raise ValueError(
            "Financial input contains blank or non-numeric values in required columns."
        )

    return financial_data.sort_values("year").reset_index(drop=True)


def build_forecast(
    latest_year_data: pd.Series,
    forecast_start_year: int,
    forecast_end_year: int,
    revenue_growth: float,
    operating_margin: float,
    tax_rate: float,
    capex_as_pct_revenue: float,
    discount_rate: float,
) -> pd.DataFrame:
    """Build the explicit forecast period."""
    rows = []
    prior_revenue = latest_year_data["revenue"]

    for year in range(forecast_start_year, forecast_end_year + 1):
        forecast_revenue = prior_revenue * (1 + revenue_growth)
        operating_profit = forecast_revenue * operating_margin
        tax = operating_profit * tax_rate
        nopat = operating_profit - tax
        capex = forecast_revenue * capex_as_pct_revenue
        fcff = nopat - capex
        year_number = year - forecast_start_year + 1
        discount_factor = 1 / ((1 + discount_rate) ** year_number)
        pv_fcf = fcff * discount_factor

        rows.append(
            {
                "section": "forecast",
                "year": year,
                "revenue": forecast_revenue,
                "operating_profit": operating_profit,
                "tax": tax,
                "NOPAT": nopat,
                "capex": capex,
                "free_cash_flow_to_firm": fcff,
                "discount_factor": discount_factor,
                "present_value_of_fcf": pv_fcf,
                "terminal_value": "",
                "present_value_of_terminal_value": "",
                "enterprise_value": "",
                "equity_value": "",
                "notes": "First-pass simplified DCF forecast row.",
            }
        )

        prior_revenue = forecast_revenue

    return pd.DataFrame(rows)


def build_summary_rows(
    forecast: pd.DataFrame,
    latest_year_data: pd.Series,
    discount_rate: float,
    terminal_growth_rate: float,
    tax_note: str,
) -> pd.DataFrame:
    """Build valuation summary rows for the output CSV."""
    if discount_rate <= terminal_growth_rate:
        raise ValueError("discount_rate_base must be greater than terminal_growth_rate.")

    final_fcf = forecast["free_cash_flow_to_firm"].iloc[-1]
    final_discount_factor = forecast["discount_factor"].iloc[-1]
    terminal_value = final_fcf * (1 + terminal_growth_rate) / (
        discount_rate - terminal_growth_rate
    )
    pv_terminal_value = terminal_value * final_discount_factor
    enterprise_value = forecast["present_value_of_fcf"].sum() + pv_terminal_value
    equity_value = enterprise_value + latest_year_data["cash"] - latest_year_data["total_debt"]

    summary_items = [
        ("terminal_value", terminal_value, "Gordon Growth terminal value."),
        (
            "present_value_of_terminal_value",
            pv_terminal_value,
            "Terminal value discounted to present value.",
        ),
        ("enterprise_value", enterprise_value, "PV of forecast FCFF plus PV of terminal value."),
        (
            "equity_value",
            equity_value,
            "Enterprise value plus cash minus total debt from latest historical year.",
        ),
    ]

    rows = []
    for item, value, note in summary_items:
        rows.append(
            {
                "section": "summary",
                "year": item,
                "revenue": "",
                "operating_profit": "",
                "tax": "",
                "NOPAT": "",
                "capex": "",
                "free_cash_flow_to_firm": "",
                "discount_factor": "",
                "present_value_of_fcf": "",
                "terminal_value": value if item == "terminal_value" else "",
                "present_value_of_terminal_value": (
                    value if item == "present_value_of_terminal_value" else ""
                ),
                "enterprise_value": value if item == "enterprise_value" else "",
                "equity_value": value if item == "equity_value" else "",
                "notes": f"{note} {tax_note} First-pass simplified DCF, not final valuation.",
            }
        )

    return pd.DataFrame(rows), enterprise_value, equity_value


def calculate_valuation_from_assumptions(
    latest_year_data: pd.Series,
    forecast_start_year: int,
    forecast_end_year: int,
    revenue_growth: float,
    operating_margin: float,
    tax_rate: float,
    capex_as_pct_revenue: float,
    discount_rate: float,
    terminal_growth_rate: float,
) -> tuple[float, float]:
    """Calculate enterprise value and equity value for one DCF scenario."""
    forecast = build_forecast(
        latest_year_data=latest_year_data,
        forecast_start_year=forecast_start_year,
        forecast_end_year=forecast_end_year,
        revenue_growth=revenue_growth,
        operating_margin=operating_margin,
        tax_rate=tax_rate,
        capex_as_pct_revenue=capex_as_pct_revenue,
        discount_rate=discount_rate,
    )
    _, enterprise_value, equity_value = build_summary_rows(
        forecast=forecast,
        latest_year_data=latest_year_data,
        discount_rate=discount_rate,
        terminal_growth_rate=terminal_growth_rate,
        tax_note="",
    )
    return enterprise_value, equity_value


def build_sensitivity_table(
    latest_year_data: pd.Series,
    forecast_start_year: int,
    forecast_end_year: int,
    revenue_growth: float,
    operating_margin: float,
    tax_rate: float,
    capex_as_pct_revenue: float,
    discount_rates: list[tuple[str, float]],
    terminal_growth_rates: list[tuple[str, float]],
) -> pd.DataFrame:
    """Build first-pass simplified DCF sensitivity table for equity value."""
    rows = []
    for discount_rate_label, discount_rate in discount_rates:
        for terminal_growth_label, terminal_growth_rate in terminal_growth_rates:
            enterprise_value, equity_value = calculate_valuation_from_assumptions(
                latest_year_data=latest_year_data,
                forecast_start_year=forecast_start_year,
                forecast_end_year=forecast_end_year,
                revenue_growth=revenue_growth,
                operating_margin=operating_margin,
                tax_rate=tax_rate,
                capex_as_pct_revenue=capex_as_pct_revenue,
                discount_rate=discount_rate,
                terminal_growth_rate=terminal_growth_rate,
            )
            rows.append(
                {
                    "section": "first-pass simplified DCF sensitivity",
                    "discount_rate_case": discount_rate_label,
                    "discount_rate": discount_rate,
                    "terminal_growth_case": terminal_growth_label,
                    "terminal_growth_rate": terminal_growth_rate,
                    "enterprise_value": enterprise_value,
                    "equity_value": equity_value,
                    "notes": "Sensitivity recalculates enterprise value and equity value; not a final valuation.",
                }
            )

    return pd.DataFrame(rows)


def print_summary(
    latest_year: int,
    forecast_start_year: int,
    forecast_end_year: int,
    enterprise_value: float,
    equity_value: float,
    tax_note: str,
    sensitivity: pd.DataFrame,
) -> None:
    """Print a clean terminal summary."""
    print("\nFPT First-Pass Simplified DCF Summary")
    print("=" * 38)
    print("This is a first-pass simplified DCF, not a final valuation.")
    print(f"Latest historical year: {latest_year}")
    print(f"Forecast period: {forecast_start_year} to {forecast_end_year}")
    if "Temporary" in tax_note:
        print(f"Tax rate warning: {tax_note}")
    print(f"Enterprise value: {enterprise_value:,.3f} billion VND")
    print(f"Equity value: {equity_value:,.3f} billion VND")
    print("\nFirst-pass simplified DCF sensitivity:")
    print(f"Base-case equity value: {equity_value:,.3f} billion VND")
    print(
        "Lowest sensitivity equity value: "
        f"{sensitivity['equity_value'].min():,.3f} billion VND"
    )
    print(
        "Highest sensitivity equity value: "
        f"{sensitivity['equity_value'].max():,.3f} billion VND"
    )
    print(f"Output file: {OUTPUT_FILE}")
    print(f"Sensitivity output file: {SENSITIVITY_OUTPUT_FILE}")


def main() -> None:
    """Run the first-pass DCF workflow."""
    financial_data = prepare_financial_data(load_csv(FINANCIAL_INPUT))
    assumptions = load_assumptions(ASSUMPTIONS_INPUT)

    latest_year_data = financial_data.iloc[-1]
    latest_year = int(latest_year_data["year"])

    forecast_start_year = parse_year(
        assumptions["forecast_start_year"], "forecast_start_year"
    )
    forecast_end_year = parse_year(assumptions["forecast_end_year"], "forecast_end_year")
    if forecast_end_year < forecast_start_year:
        raise ValueError("forecast_end_year must be greater than or equal to forecast_start_year.")

    revenue_growth = parse_percent(assumptions["revenue_growth_base"], "revenue_growth_base")
    operating_margin = parse_percent(
        assumptions["operating_margin_base"], "operating_margin_base"
    )
    tax_rate, tax_note = get_tax_rate(assumptions)
    capex_as_pct_revenue = parse_percent(
        assumptions["capex_as_pct_revenue"], "capex_as_pct_revenue"
    )
    terminal_growth_rate = parse_percent(
        assumptions["terminal_growth_rate"], "terminal_growth_rate"
    )
    terminal_growth_rates = [
        ("terminal_growth_minus_1pct", terminal_growth_rate - 0.01),
        ("terminal_growth_base", terminal_growth_rate),
        ("terminal_growth_plus_1pct", terminal_growth_rate + 0.01),
    ]
    discount_rates = [
        ("discount_rate_low", parse_percent(assumptions["discount_rate_low"], "discount_rate_low")),
        (
            "discount_rate_base",
            parse_percent(assumptions["discount_rate_base"], "discount_rate_base"),
        ),
        (
            "discount_rate_high",
            parse_percent(assumptions["discount_rate_high"], "discount_rate_high"),
        ),
    ]
    discount_rate = parse_percent(assumptions["discount_rate_base"], "discount_rate_base")

    forecast = build_forecast(
        latest_year_data=latest_year_data,
        forecast_start_year=forecast_start_year,
        forecast_end_year=forecast_end_year,
        revenue_growth=revenue_growth,
        operating_margin=operating_margin,
        tax_rate=tax_rate,
        capex_as_pct_revenue=capex_as_pct_revenue,
        discount_rate=discount_rate,
    )

    summary, enterprise_value, equity_value = build_summary_rows(
        forecast=forecast,
        latest_year_data=latest_year_data,
        discount_rate=discount_rate,
        terminal_growth_rate=terminal_growth_rate,
        tax_note=tax_note,
    )

    output = pd.concat([forecast, summary], ignore_index=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(OUTPUT_FILE, index=False)

    sensitivity = build_sensitivity_table(
        latest_year_data=latest_year_data,
        forecast_start_year=forecast_start_year,
        forecast_end_year=forecast_end_year,
        revenue_growth=revenue_growth,
        operating_margin=operating_margin,
        tax_rate=tax_rate,
        capex_as_pct_revenue=capex_as_pct_revenue,
        discount_rates=discount_rates,
        terminal_growth_rates=terminal_growth_rates,
    )
    sensitivity.to_csv(SENSITIVITY_OUTPUT_FILE, index=False)

    print_summary(
        latest_year=latest_year,
        forecast_start_year=forecast_start_year,
        forecast_end_year=forecast_end_year,
        enterprise_value=enterprise_value,
        equity_value=equity_value,
        tax_note=tax_note,
        sensitivity=sensitivity,
    )


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
