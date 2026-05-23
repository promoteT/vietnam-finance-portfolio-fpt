"""
Chart generation script for the FPT Valuation & Investment Research project.

Run this script from the project root:
    python 01_fpt_valuation/notebooks/create_charts.py

The script uses existing analysis output files only. It does not fabricate or
download any data.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


FINANCIAL_INPUT = Path("01_fpt_valuation/output/financial_analysis_output.csv")
PRICE_INPUT = Path("01_fpt_valuation/output/price_analysis_output.csv")
CHART_OUTPUT_DIR = Path("01_fpt_valuation/output/charts")


def load_csv(file_path: Path, required_columns: list[str]) -> pd.DataFrame:
    """Load a CSV file and validate that required columns exist."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {file_path}\n"
            "Run the related analysis script first, then try again."
        )

    data = pd.read_csv(file_path)
    missing_columns = [column for column in required_columns if column not in data.columns]
    if missing_columns:
        raise ValueError(
            f"{file_path} is missing required column(s): "
            f"{', '.join(missing_columns)}"
        )

    return data


def save_current_chart(output_file: Path) -> None:
    """Save the current Matplotlib chart with consistent formatting."""
    plt.tight_layout()
    plt.savefig(output_file, dpi=160)
    plt.close()
    print(f"Saved chart: {output_file}")


def plot_revenue_and_net_income(financial_data: pd.DataFrame) -> None:
    """Create a line chart of revenue and net income by year."""
    plt.figure(figsize=(9, 5))
    plt.plot(financial_data["year"], financial_data["revenue"], marker="o", label="Revenue")
    plt.plot(
        financial_data["year"],
        financial_data["net_income"],
        marker="o",
        label="Net income",
    )
    plt.title("FPT Revenue and Net Income")
    plt.xlabel("Year")
    plt.ylabel("Billion VND")
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "revenue_and_net_income.png")


def plot_margins(financial_data: pd.DataFrame) -> None:
    """Create a line chart of gross, operating, and net margins."""
    plt.figure(figsize=(9, 5))
    plt.plot(
        financial_data["year"],
        financial_data["gross_margin"],
        marker="o",
        label="Gross margin",
    )
    plt.plot(
        financial_data["year"],
        financial_data["operating_margin"],
        marker="o",
        label="Operating margin",
    )
    plt.plot(
        financial_data["year"],
        financial_data["net_margin"],
        marker="o",
        label="Net margin",
    )
    plt.title("FPT Profit Margins")
    plt.xlabel("Year")
    plt.ylabel("Margin")
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda value, _: f"{value:.0%}"))
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "margins.png")


def plot_roe_roa(financial_data: pd.DataFrame) -> None:
    """Create a line chart of ROE and ROA."""
    plt.figure(figsize=(9, 5))
    plt.plot(financial_data["year"], financial_data["ROE"], marker="o", label="ROE")
    plt.plot(financial_data["year"], financial_data["ROA"], marker="o", label="ROA")
    plt.title("FPT ROE and ROA")
    plt.xlabel("Year")
    plt.ylabel("Return")
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda value, _: f"{value:.0%}"))
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "roe_roa.png")


def plot_debt_and_cash(financial_data: pd.DataFrame) -> None:
    """Create a line chart of total debt and cash by year."""
    plt.figure(figsize=(9, 5))
    plt.plot(
        financial_data["year"],
        financial_data["total_debt"],
        marker="o",
        label="Total debt",
    )
    plt.plot(financial_data["year"], financial_data["cash"], marker="o", label="Cash")
    plt.title("FPT Total Debt and Cash")
    plt.xlabel("Year")
    plt.ylabel("Billion VND")
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "debt_and_cash.png")


def prepare_price_data(price_data: pd.DataFrame) -> pd.DataFrame:
    """Clean date and numeric price-analysis columns for charting."""
    price_data = price_data.copy()
    price_data["date"] = pd.to_datetime(price_data["date"], errors="coerce")
    price_data["close_price"] = pd.to_numeric(price_data["close_price"], errors="coerce")
    price_data["cumulative_return"] = pd.to_numeric(
        price_data["cumulative_return"], errors="coerce"
    )
    price_data = price_data.sort_values("date").reset_index(drop=True)
    return price_data


def plot_stock_price(price_data: pd.DataFrame) -> None:
    """Create a line chart of close price over time."""
    valid_data = price_data.dropna(subset=["date", "close_price"])
    if valid_data.empty:
        print("Skipped stock_price.png: no valid close_price data available.")
        return

    plt.figure(figsize=(10, 5))
    plt.plot(valid_data["date"], valid_data["close_price"], label="Close price")
    plt.title("FPT Stock Price")
    plt.xlabel("Date")
    plt.ylabel("Close price")
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "stock_price.png")


def plot_cumulative_return(price_data: pd.DataFrame) -> None:
    """Create a line chart of cumulative return over time."""
    valid_data = price_data.dropna(subset=["date", "cumulative_return"])
    if valid_data.empty:
        print("Skipped cumulative_return.png: no valid cumulative_return data available.")
        return

    plt.figure(figsize=(10, 5))
    plt.plot(valid_data["date"], valid_data["cumulative_return"], label="Cumulative return")
    plt.title("FPT Cumulative Return")
    plt.xlabel("Date")
    plt.ylabel("Cumulative return")
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda value, _: f"{value:.0%}"))
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "cumulative_return.png")


def main() -> None:
    """Run the full chart generation workflow."""
    CHART_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    financial_data = load_csv(
        FINANCIAL_INPUT,
        [
            "year",
            "revenue",
            "net_income",
            "gross_margin",
            "operating_margin",
            "net_margin",
            "ROE",
            "ROA",
            "total_debt",
            "cash",
        ],
    )
    price_data = load_csv(PRICE_INPUT, ["date", "close_price", "cumulative_return"])

    financial_data = financial_data.sort_values("year").reset_index(drop=True)
    price_data = prepare_price_data(price_data)

    plot_revenue_and_net_income(financial_data)
    plot_margins(financial_data)
    plot_roe_roa(financial_data)
    plot_debt_and_cash(financial_data)
    plot_stock_price(price_data)
    plot_cumulative_return(price_data)


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
