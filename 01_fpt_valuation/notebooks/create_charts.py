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
DCF_SENSITIVITY_INPUT = Path("01_fpt_valuation/output/dcf_sensitivity_output.csv")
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
    """Create an indexed chart of revenue and net income growth."""
    indexed_data = financial_data.copy()
    indexed_data["revenue_index"] = indexed_data["revenue"] / indexed_data["revenue"].iloc[0] * 100
    indexed_data["net_income_index"] = (
        indexed_data["net_income"] / indexed_data["net_income"].iloc[0] * 100
    )

    plt.figure(figsize=(9, 5))
    plt.plot(
        indexed_data["year"],
        indexed_data["revenue_index"],
        marker="o",
        label="Revenue index",
    )
    plt.plot(
        indexed_data["year"],
        indexed_data["net_income_index"],
        marker="o",
        label="Net income index",
    )
    plt.title("FPT Revenue and Net Income Growth (2021 = 100)")
    plt.xlabel("Year")
    plt.ylabel("Index (2021 = 100)")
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
        label="Operating profit / EBIT proxy margin",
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
    price_data["drawdown"] = pd.to_numeric(price_data["drawdown"], errors="coerce")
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
    plt.ylabel("Close price (thousand VND)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "stock_price.png")


def plot_drawdown(price_data: pd.DataFrame) -> None:
    """Create a line chart of drawdown over time."""
    valid_data = price_data.dropna(subset=["date", "drawdown"])
    if valid_data.empty:
        print("Skipped drawdown.png: no valid drawdown data available.")
        return

    plt.figure(figsize=(10, 5))
    plt.plot(valid_data["date"], valid_data["drawdown"], label="Drawdown")
    plt.title("FPT Drawdown")
    plt.xlabel("Date")
    plt.ylabel("Drawdown")
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda value, _: f"{value:.0%}"))
    plt.legend()
    plt.grid(True, alpha=0.3)
    save_current_chart(CHART_OUTPUT_DIR / "drawdown.png")


def plot_dcf_sensitivity(sensitivity_data: pd.DataFrame) -> None:
    """Create a heatmap-style chart of DCF equity value sensitivity."""
    sensitivity_data = sensitivity_data.copy()
    sensitivity_data["discount_rate"] = pd.to_numeric(
        sensitivity_data["discount_rate"], errors="coerce"
    )
    sensitivity_data["terminal_growth_rate"] = pd.to_numeric(
        sensitivity_data["terminal_growth_rate"], errors="coerce"
    )
    sensitivity_data["equity_value"] = pd.to_numeric(
        sensitivity_data["equity_value"], errors="coerce"
    )
    sensitivity_data = sensitivity_data.dropna(
        subset=["discount_rate", "terminal_growth_rate", "equity_value"]
    )
    if sensitivity_data.empty:
        print("Skipped dcf_sensitivity.png: no valid sensitivity data available.")
        return

    pivot = sensitivity_data.pivot(
        index="terminal_growth_rate",
        columns="discount_rate",
        values="equity_value",
    ).sort_index(ascending=False)

    plt.figure(figsize=(8, 5))
    image = plt.imshow(pivot.values, aspect="auto", cmap="Blues")
    plt.colorbar(image, label="Equity value (billion VND)")
    plt.title("FPT DCF Sensitivity: Equity Value")
    plt.xlabel("Discount rate")
    plt.ylabel("Terminal growth rate")
    plt.xticks(
        range(len(pivot.columns)),
        [f"{value:.0%}" for value in pivot.columns],
    )
    plt.yticks(
        range(len(pivot.index)),
        [f"{value:.0%}" for value in pivot.index],
    )

    value_range = pivot.values.max() - pivot.values.min()
    threshold = pivot.values.min() + value_range * 0.55
    for row_index, terminal_growth_rate in enumerate(pivot.index):
        for col_index, discount_rate in enumerate(pivot.columns):
            value = pivot.loc[terminal_growth_rate, discount_rate]
            text_color = "white" if value > threshold else "black"
            plt.text(
                col_index,
                row_index,
                f"{value:,.0f}",
                ha="center",
                va="center",
                color=text_color,
                fontsize=9,
            )

    save_current_chart(CHART_OUTPUT_DIR / "dcf_sensitivity.png")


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
    price_data = load_csv(PRICE_INPUT, ["date", "close_price", "drawdown"])
    sensitivity_data = load_csv(
        DCF_SENSITIVITY_INPUT,
        ["discount_rate", "terminal_growth_rate", "equity_value"],
    )

    financial_data = financial_data.sort_values("year").reset_index(drop=True)
    price_data = prepare_price_data(price_data)

    plot_revenue_and_net_income(financial_data)
    plot_margins(financial_data)
    plot_roe_roa(financial_data)
    plot_debt_and_cash(financial_data)
    plot_stock_price(price_data)
    plot_drawdown(price_data)
    plot_dcf_sensitivity(sensitivity_data)


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
