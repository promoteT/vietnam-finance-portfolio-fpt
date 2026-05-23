"""
Financial analysis script for the FPT Valuation & Investment Research project.

This script uses the existing financial dataset in:
    01_fpt_valuation/data/financial_statements_fpt.csv

It does not create or assume any new financial data. All calculations are based
only on the values already present in the CSV file.
"""

from pathlib import Path

import numpy as np
import pandas as pd


INPUT_FILE = Path("01_fpt_valuation/data/financial_statements_fpt.csv")
OUTPUT_FILE = Path("01_fpt_valuation/output/financial_analysis_output.csv")

REQUIRED_COLUMNS = [
    "year",
    "revenue",
    "gross_profit",
    "operating_profit",
    "net_income",
    "total_assets",
    "total_equity",
    "total_debt",
    "cash",
    "operating_cash_flow",
    "capex",
    "free_cash_flow",
]


def load_financial_data(file_path: Path) -> pd.DataFrame:
    """Load the financial dataset from CSV."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {file_path}\n"
            "Run this script from the project root and confirm the CSV exists."
        )

    financial_data = pd.read_csv(file_path)
    validate_required_columns(financial_data)
    return financial_data


def validate_required_columns(financial_data: pd.DataFrame) -> None:
    """Check that all required columns are available before analysis."""
    missing_columns = [
        column for column in REQUIRED_COLUMNS if column not in financial_data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required column(s): "
            f"{', '.join(missing_columns)}.\n"
            f"Required columns are: {', '.join(REQUIRED_COLUMNS)}"
        )


def clean_financial_data(financial_data: pd.DataFrame) -> pd.DataFrame:
    """Convert data types and sort by year."""
    financial_data = financial_data.copy()

    financial_data["year"] = pd.to_numeric(financial_data["year"], errors="coerce")
    for column in REQUIRED_COLUMNS:
        if column != "year":
            financial_data[column] = pd.to_numeric(financial_data[column], errors="coerce")

    invalid_years = financial_data["year"].isna().sum()
    if invalid_years:
        raise ValueError(f"{invalid_years} row(s) have invalid fiscal years.")

    financial_data = financial_data.sort_values("year").reset_index(drop=True)
    financial_data["year"] = financial_data["year"].astype(int)
    return financial_data


def safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    """Divide two series and return blank values where the denominator is zero."""
    denominator = denominator.replace(0, np.nan)
    return numerator / denominator


def calculate_financial_metrics(financial_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate growth, profitability, leverage, and cash flow metrics."""
    financial_data = financial_data.copy()

    financial_data["revenue_growth"] = financial_data["revenue"].pct_change()
    financial_data["gross_profit_growth"] = financial_data["gross_profit"].pct_change()
    financial_data["operating_profit_growth"] = financial_data[
        "operating_profit"
    ].pct_change()
    financial_data["net_income_growth"] = financial_data["net_income"].pct_change()

    financial_data["gross_margin"] = safe_divide(
        financial_data["gross_profit"], financial_data["revenue"]
    )
    financial_data["operating_margin"] = safe_divide(
        financial_data["operating_profit"], financial_data["revenue"]
    )
    financial_data["net_margin"] = safe_divide(
        financial_data["net_income"], financial_data["revenue"]
    )
    financial_data["ROA"] = safe_divide(
        financial_data["net_income"], financial_data["total_assets"]
    )
    financial_data["ROE"] = safe_divide(
        financial_data["net_income"], financial_data["total_equity"]
    )
    financial_data["debt_to_equity"] = safe_divide(
        financial_data["total_debt"], financial_data["total_equity"]
    )
    financial_data["cash_to_debt"] = safe_divide(
        financial_data["cash"], financial_data["total_debt"]
    )
    financial_data["free_cash_flow_margin"] = safe_divide(
        financial_data["free_cash_flow"], financial_data["revenue"]
    )

    return financial_data


def calculate_cagr(start_value: float, end_value: float, periods: int) -> float:
    """Calculate CAGR while avoiding invalid values."""
    if periods <= 0 or start_value <= 0 or end_value <= 0:
        return np.nan
    return (end_value / start_value) ** (1 / periods) - 1


def export_results(financial_data: pd.DataFrame, output_file: Path) -> None:
    """Save the analysis output to CSV."""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    financial_data.to_csv(output_file, index=False)


def format_percent(value: float) -> str:
    """Format a decimal ratio as a percentage."""
    if pd.isna(value):
        return "N/A"
    return f"{value:.2%}"


def format_number(value: float) -> str:
    """Format a numeric value for terminal output."""
    if pd.isna(value):
        return "N/A"
    return f"{value:,.3f}"


def print_summary(financial_data: pd.DataFrame) -> None:
    """Print a clear terminal summary of key financial metrics."""
    first_row = financial_data.iloc[0]
    latest_row = financial_data.iloc[-1]
    periods = int(latest_row["year"] - first_row["year"])

    revenue_cagr = calculate_cagr(first_row["revenue"], latest_row["revenue"], periods)
    net_income_cagr = calculate_cagr(
        first_row["net_income"], latest_row["net_income"], periods
    )

    print("\nFPT Financial Analysis Summary")
    print("=" * 30)
    print(f"Year range: {int(first_row['year'])} to {int(latest_row['year'])}")
    print(f"Revenue CAGR: {format_percent(revenue_cagr)}")
    print(f"Net income CAGR: {format_percent(net_income_cagr)}")
    print(f"Latest gross margin: {format_percent(latest_row['gross_margin'])}")
    print(f"Latest net margin: {format_percent(latest_row['net_margin'])}")
    print(f"Latest ROE: {format_percent(latest_row['ROE'])}")
    print(f"Latest debt-to-equity: {format_percent(latest_row['debt_to_equity'])}")
    print(
        "Latest free cash flow: "
        f"{format_number(latest_row['free_cash_flow'])} billion VND"
    )
    print(f"\nAnalysis exported to: {OUTPUT_FILE}")


def main() -> None:
    """Run the full financial analysis workflow."""
    financial_data = load_financial_data(INPUT_FILE)
    financial_data = clean_financial_data(financial_data)
    financial_data = calculate_financial_metrics(financial_data)
    export_results(financial_data, OUTPUT_FILE)
    print_summary(financial_data)


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
