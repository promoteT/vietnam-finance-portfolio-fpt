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

NUMERIC_COLUMNS = [column for column in REQUIRED_COLUMNS if column != "year"]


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


def require_numeric_columns(
    original_data: pd.DataFrame, cleaned_data: pd.DataFrame, columns: list[str]
) -> None:
    """Stop if a required numeric field contains a non-numeric value."""
    errors = []
    for column in columns:
        original_non_blank = original_data[column].notna() & (
            original_data[column].astype(str).str.strip() != ""
        )
        invalid_values = original_non_blank & cleaned_data[column].isna()
        if invalid_values.any():
            row_numbers = (original_data.index[invalid_values] + 2).astype(str).tolist()
            errors.append(f"{column} has non-numeric value(s) on CSV row(s): {', '.join(row_numbers)}")

    if errors:
        raise ValueError("Non-numeric financial data found:\n- " + "\n- ".join(errors))


def validate_financial_logic(financial_data: pd.DataFrame) -> None:
    """Run finance-aware checks before calculating metrics."""
    errors = []

    if financial_data["year"].duplicated().any():
        duplicate_years = financial_data.loc[
            financial_data["year"].duplicated(keep=False), "year"
        ].astype(int)
        errors.append(
            "Duplicate fiscal year(s) found: "
            f"{', '.join(map(str, sorted(duplicate_years.unique())))}"
        )

    negative_checks = {
        "revenue": "Revenue should not be negative.",
        "total_assets": "Total assets should not be negative.",
        "total_equity": "Total equity should not be negative.",
    }
    for column, message in negative_checks.items():
        if (financial_data[column] < 0).any():
            years = financial_data.loc[financial_data[column] < 0, "year"].astype(int)
            errors.append(f"{message} Review year(s): {', '.join(map(str, years))}")

    positive_capex = financial_data["capex"] > 0
    if positive_capex.any():
        years = financial_data.loc[positive_capex, "year"].astype(int)
        errors.append(
            "Capex should be recorded as a negative historical cash outflow. "
            f"Review year(s): {', '.join(map(str, years))}"
        )

    revenue_for_margins = financial_data["revenue"].replace(0, np.nan)
    margin_checks = {
        "gross_margin": financial_data["gross_profit"] / revenue_for_margins,
        "operating_margin": financial_data["operating_profit"] / revenue_for_margins,
        "net_margin": financial_data["net_income"] / revenue_for_margins,
    }
    for margin_name, margin_values in margin_checks.items():
        suspicious = (margin_values > 1) | (margin_values < -1)
        if suspicious.any():
            years = financial_data.loc[suspicious, "year"].astype(int)
            errors.append(
                f"{margin_name} is above 100% or below -100%. "
                f"Review year(s): {', '.join(map(str, years))}"
            )

    if errors:
        raise ValueError("Financial validation failed:\n- " + "\n- ".join(errors))


def clean_financial_data(financial_data: pd.DataFrame) -> pd.DataFrame:
    """Convert data types, validate financial logic, and sort by year."""
    original_data = financial_data.copy()
    financial_data = financial_data.copy()

    financial_data["year"] = pd.to_numeric(financial_data["year"], errors="coerce")
    for column in NUMERIC_COLUMNS:
        financial_data[column] = pd.to_numeric(financial_data[column], errors="coerce")

    require_numeric_columns(original_data, financial_data, REQUIRED_COLUMNS)

    if financial_data[REQUIRED_COLUMNS].isna().any().any():
        blank_columns = financial_data[REQUIRED_COLUMNS].columns[
            financial_data[REQUIRED_COLUMNS].isna().any()
        ].tolist()
        raise ValueError(
            "Required financial columns contain blank values: "
            f"{', '.join(blank_columns)}"
        )

    financial_data["year"] = financial_data["year"].astype(int)
    validate_financial_logic(financial_data)

    return financial_data.sort_values("year").reset_index(drop=True)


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

    financial_data["average_total_assets"] = (
        financial_data["total_assets"] + financial_data["total_assets"].shift(1)
    ) / 2
    financial_data["average_total_equity"] = (
        financial_data["total_equity"] + financial_data["total_equity"].shift(1)
    ) / 2
    financial_data["ROA"] = safe_divide(
        financial_data["net_income"], financial_data["average_total_assets"]
    )
    financial_data["ROE"] = safe_divide(
        financial_data["net_income"], financial_data["average_total_equity"]
    )
    financial_data["ROA_method"] = np.where(
        financial_data["average_total_assets"].isna(),
        "not_available_first_year_prior_balance_missing",
        "average_total_assets",
    )
    financial_data["ROE_method"] = np.where(
        financial_data["average_total_equity"].isna(),
        "not_available_first_year_prior_balance_missing",
        "average_total_equity",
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
    print("ROE/ROA methodology: average balance denominators where prior year is available.")
    print("Operating profit note: reported operating profit / EBIT proxy, not adjusted EBIT.")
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
        raise SystemExit(1)
