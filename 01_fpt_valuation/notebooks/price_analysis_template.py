"""
Price analysis template for the FPT Valuation & Investment Research project.

This script is designed to work with real historical price data saved as a CSV.
Do not fabricate price data. Replace the placeholder input path with a CSV from
a reliable source before running the analysis.

Expected CSV columns:
    - date: trading date
    - close: closing share price
"""

from pathlib import Path

import pandas as pd


INPUT_FILE = Path("../data/fpt_price_data.csv")
OUTPUT_FILE = Path("../output/fpt_price_analysis_results.csv")
TRADING_DAYS_PER_YEAR = 252


def load_price_data(file_path: Path) -> pd.DataFrame:
    """Load historical price data from a CSV file."""
    price_data = pd.read_csv(file_path, parse_dates=["date"])
    price_data = price_data.sort_values("date").reset_index(drop=True)

    required_columns = {"date", "close"}
    missing_columns = required_columns.difference(price_data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    return price_data


def calculate_daily_returns(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily percentage returns from closing prices."""
    price_data = price_data.copy()
    price_data["daily_return"] = price_data["close"].pct_change()
    return price_data


def calculate_cumulative_returns(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate cumulative returns from daily returns."""
    price_data = price_data.copy()
    price_data["cumulative_return"] = (1 + price_data["daily_return"]).cumprod() - 1
    return price_data


def calculate_volatility(price_data: pd.DataFrame) -> float:
    """Calculate annualized volatility from daily returns."""
    return price_data["daily_return"].std() * (TRADING_DAYS_PER_YEAR ** 0.5)


def calculate_maximum_drawdown(price_data: pd.DataFrame) -> pd.DataFrame:
    """Calculate drawdown and maximum drawdown from closing prices."""
    price_data = price_data.copy()
    price_data["running_max_close"] = price_data["close"].cummax()
    price_data["drawdown"] = price_data["close"] / price_data["running_max_close"] - 1
    price_data["maximum_drawdown"] = price_data["drawdown"].cummin()
    return price_data


def export_results(price_data: pd.DataFrame, output_file: Path) -> None:
    """Export analysis results to a CSV file."""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    price_data.to_csv(output_file, index=False)


def main() -> None:
    """Run the price analysis workflow."""
    price_data = load_price_data(INPUT_FILE)
    price_data = calculate_daily_returns(price_data)
    price_data = calculate_cumulative_returns(price_data)
    price_data = calculate_maximum_drawdown(price_data)

    annualized_volatility = calculate_volatility(price_data)
    price_data["annualized_volatility"] = annualized_volatility

    export_results(price_data, OUTPUT_FILE)

    print(f"Analysis exported to: {OUTPUT_FILE}")
    print(f"Annualized volatility: {annualized_volatility:.2%}")
    print(f"Maximum drawdown: {price_data['maximum_drawdown'].min():.2%}")


if __name__ == "__main__":
    main()
