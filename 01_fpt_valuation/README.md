# FPT Valuation & Investment Research

This project is the first case study in the Vietnam Finance Portfolio. It is designed to support a complete equity research workflow for FPT Corporation, including data collection, price analysis, financial modeling, valuation, and investment memo writing.

No real FPT financial data is included at this stage. The CSV files in the `data/` folder are templates only. Replace the placeholder rows with real, sourced data before running analysis or building the final valuation.

## Data Templates

### `data/financial_statements_template.csv`

Use this file to enter historical financial statement data by year.

Columns include:

- `year`
- `revenue`
- `gross_profit`
- `operating_profit`
- `net_income`
- `total_assets`
- `total_equity`
- `total_debt`
- `cash`
- `operating_cash_flow`
- `capex`
- `free_cash_flow`

This file connects directly to the Excel valuation model. The historical financials should support the income statement forecast, balance sheet forecast, cash flow forecast, DCF valuation, and comparable company analysis.

### `data/price_data_template.csv`

Use this file to enter historical share price data.

Columns include:

- `date`
- `close_price`
- `volume`

This file supports the Python price analysis workflow in `notebooks/price_analysis_template.py`. The Python script can be used to calculate daily returns, cumulative returns, annualized volatility, and maximum drawdown after the template is filled with real price data.

Note: the current Python template expects a closing price column. If using this CSV directly, update the script input path and column name mapping as needed.

### `data/assumptions_template.csv`

Use this file to document model assumptions clearly.

Columns include:

- `assumption`
- `value`
- `unit`
- `explanation`

This file should contain assumptions such as forecast revenue growth, operating margin, tax rate, WACC inputs, terminal growth rate, capital expenditure assumptions, working capital assumptions, and sensitivity case inputs.

## Where To Input Real Data

Input real data only inside copies of these templates or clearly named working files in the `data/` folder. Recommended working filenames:

- `financial_statements.csv`
- `price_data.csv`
- `assumptions.csv`

Keep the template files unchanged so the project always has a clean starting structure.

All real data should include a source reference in the model, memo, or a separate source log. Suitable sources may include annual reports, audited financial statements, investor presentations, stock exchange filings, and reliable market data providers.

## Connection To The Analysis Workflow

The data templates connect to the rest of the project as follows:

- Financial statement data feeds the Excel model in `model/`.
- Assumption data supports forecast drivers, WACC, terminal value, and sensitivity analysis.
- Price data feeds the Python analysis script in `notebooks/`.
- Python analysis outputs should be exported to `output/`.
- Valuation conclusions and research insights should be summarized in `report/investment_memo_template.md`.

## Recommended Workflow

1. Copy each template into a working CSV file.
2. Replace placeholder rows with real, sourced data.
3. Use the price data file in the Python analysis script.
4. Use the financial statement and assumptions files to build the Excel valuation model.
5. Export charts, tables, and analysis outputs into `output/`.
6. Write the final investment memo in `report/`.
