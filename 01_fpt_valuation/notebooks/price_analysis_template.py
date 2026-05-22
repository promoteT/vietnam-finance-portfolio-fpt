"""
Price analysis template for the FPT Valuation & Investment Research project.

This script is designed to work with real historical price data saved as a CSV.
Do not fabricate price data. Replace the placeholder input path with a CSV from
a reliable source before running the analysis.

Expected CSV columns:
    - date: trading date
    - close_price: closing share price
    - volume: trading volume
"""

from pathlib import Path

import numpy as np
import pandas as pd


INPUT_FILE = Path("01_fpt_valuation/data/price_data_template.csv")
OUTPUT_FILE = Path("01_fpt_valuation/output/price_analysis_output.csv")
REQUIRED_COLUMNS = ["date", "close_price", "volume"]
TRADING_DAYS_PER_YEAR = 252
ROLLING_WINDOW_DAYS = 30


def load_price_data(file_path: Path) -> pd.DataFrame:
    """Load historical price data from a CSV file."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {file_path}\n"
            "Run this script from the project root or check the CSV file path."
        )

    price_data = pd.read_csv(file_path)
    validate_required_columns(price_data)

    return price_data


def validate_required_columns(price_data: pd.DataFrame) -> None:
    """Check that the CSV contains all required columns."""
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in price_data.columns]

    if missing_columns:
        raise ValueError(
            "Missing required column(s): "
            f"{', '.join(missing_columns)}.\n"
            f"Required columns are: {', '.join(REQUIRED_COLUMNS)}"
        )


def clean_price_data(price_data: pd.DataFrame) -> pd.DataFrame:
    """Convert data types and sort rows by date."""
    price_data = price_data.copy()
    price_data["date"] = pd.to_datetime(price_data["date"], errors="coerce")
    price_data["close_price"] = pd.to_numeric(price_data["close_price"], errors="coerce")
    price_data["volume"] = pd.to_numeric(price_data["volume"], errors="coerce")

    invalid_dates = price_data["date"].isna().sum()
    invalid_prices = price_data["close_price"].isna().sum()

    if invalid_dates:
        print(f"Warning: {invalid_dates} row(s) have invalid dates and were kept as blank dates.")
    if invalid_prices:
        print(f"Warning: {invalid_prices} row(s) have invalid close prices and were kept as blank values.")

    price_data = price_data.sort_values("date", na_position="last").reset_index(drop=True)
    return price_data


def calculate_daily_returns(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily percentage returns from closing prices."""
    price_data = price_data.copy()
    price_data["daily_return"] = price_data["close_price"].pct_change(fill_method=None)
    return price_data


def calculate_cumulative_returns(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate cumulative returns from daily returns."""
    price_data = price_data.copy()
    price_data["cumulative_return"] = (1 + price_data["daily_return"].fillna(0)).cumprod() - 1
    price_data.loc[price_data["close_price"].isna(), "cumulative_return"] = np.nan
    return price_data


def calculate_rolling_volatility(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate annualized 30-day rolling volatility."""
    price_data = price_data.copy()
    price_data["rolling_30d_volatility"] = (
        price_data["daily_return"]
        .rolling(window=ROLLING_WINDOW_DAYS, min_periods=2)
        .std()
        * np.sqrt(TRADING_DAYS_PER_YEAR)
    )
    return price_data


def calculate_drawdown(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate drawdown and running maximum drawdown from closing prices."""
    price_data = price_data.copy()
    price_data["running_max_close_price"] = price_data["close_price"].cummax()
    price_data["drawdown"] = price_data["close_price"] / price_data["running_max_close_price"] - 1
    price_data["maximum_drawdown"] = price_data["drawdown"].cummin()
    return price_data


def export_results(price_data: pd.DataFrame, output_file: Path) -> None:
    """Export analysis results to a CSV file."""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    price_data.to_csv(output_file, index=False)


def print_summary(price_data: pd.DataFrame, input_file: Path, output_file: Path) -> None:
    """Print a clean terminal summary of the analysis."""
    valid_price_data = price_data.dropna(subset=["date", "close_price"])
    latest_drawdown = price_data["drawdown"].dropna()
    maximum_drawdown = price_data["maximum_drawdown"].dropna()
    latest_volatility = price_data["rolling_30d_volatility"].dropna()

    print("\nFPT Price Analysis Summary")
    print("=" * 26)
    print(f"Input file: {input_file}")
    print(f"Output file: {output_file}")
    print(f"Rows loaded: {len(price_data)}")
    print(f"Rows with valid date and close price: {len(valid_price_data)}")

    if valid_price_data.empty:
        print("\nNo valid price observations were available for analysis.")
        print("This is expected if the CSV still contains only placeholder values.")
        return

    print(f"Start date: {valid_price_data['date'].min().date()}")
    print(f"End date: {valid_price_data['date'].max().date()}")
    print(f"Latest close price: {valid_price_data['close_price'].iloc[-1]:,.2f}")

    if latest_volatility.empty:
        print("Latest 30-day volatility: Not enough valid return data")
    else:
        print(f"Latest 30-day volatility: {latest_volatility.iloc[-1]:.2%}")

    if latest_drawdown.empty:
        print("Latest drawdown: Not enough valid price data")
    else:
        print(f"Latest drawdown: {latest_drawdown.iloc[-1]:.2%}")

    if maximum_drawdown.empty:
        print("Maximum drawdown: Not enough valid price data")
    else:
        print(f"Maximum drawdown: {maximum_drawdown.min():.2%}")


def main() -> None:
    """Run the price analysis workflow."""
    price_data = load_price_data(INPUT_FILE)
    price_data = clean_price_data(price_data)
    price_data = calculate_daily_returns(price_data)
    price_data = calculate_cumulative_returns(price_data)
    price_data = calculate_rolling_volatility(price_data)
    price_data = calculate_drawdown(price_data)

    export_results(price_data, OUTPUT_FILE)
    print_summary(price_data, INPUT_FILE, OUTPUT_FILE)


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
