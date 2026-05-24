# FPT Valuation & Investment Research

## 1. Project Title

**FPT Valuation & Investment Research** is a first-pass equity research and valuation project for FPT Corporation. It is part of a broader finance portfolio for equity research, financial analyst, investment analysis, and consulting-related roles.

This project is not final investment advice and does not provide a buy, hold, or sell recommendation.

## 2. Objective

The objective is to demonstrate a practical, reproducible finance workflow:

- Source and organize public company data.
- Build clean historical financial and market datasets.
- Analyze financial performance, profitability, leverage, cash flow, and stock behavior.
- Create a first-pass simplified DCF model and sensitivity analysis.
- Produce charts and an investment memo suitable for a finance portfolio.

## 3. Data Sources

The project uses local source files stored in the repository:

- FPT Corporation annual reports and financial statements in `data/raw/reports/fpt_corporation/`
- FPT/HOSE market price workbook in `data/market_data/`
- Working financial dataset: `data/financial_statements_fpt.csv`
- Working price dataset: `data/price_data_fpt.csv`
- DCF assumptions: `data/assumptions_fpt.csv`
- Source logs: `data/source_log_fpt.csv` and `data/source_log_fpt_v2.csv`

Raw source PDFs and Excel files should not be manually edited. Extracted data should be recorded in the working CSV files and documented in the source logs.

## 4. Project Structure

```text
01_fpt_valuation/
├── data/
│   ├── financial_statements_fpt.csv
│   ├── price_data_fpt.csv
│   ├── assumptions_fpt.csv
│   ├── source_log_fpt.csv
│   ├── source_log_fpt_v2.csv
│   ├── financial_data_dictionary.md
│   ├── market_data_dictionary.md
│   ├── raw/
│   └── market_data/
├── model/
│   └── excel_model_instructions.md
├── notebooks/
│   ├── financial_analysis.py
│   ├── price_analysis_template.py
│   ├── create_charts.py
│   └── dcf_model.py
├── output/
│   ├── financial_analysis_output.csv
│   ├── price_analysis_output.csv
│   ├── dcf_model_output.csv
│   ├── dcf_sensitivity_output.csv
│   └── charts/
└── report/
    └── investment_memo.md
```

## 5. Methodology

The project follows a structured first-pass equity research process:

1. Extract historical financial data for 2021-2025.
2. Convert market price data into a clean daily price dataset.
3. Validate financial inputs for duplicate years, missing fields, non-numeric values, negative key balances, capex sign convention, and suspicious margins.
4. Calculate growth, margins, average-balance ROA and ROE where possible, leverage, cash-to-debt, and free cash flow margin.
5. Calculate daily stock returns, cumulative return, rolling 30-day volatility, drawdown, and maximum drawdown.
6. Build a first-pass simplified DCF using `FCFF = NOPAT + D&A - capex - working capital investment`.
7. Run DCF sensitivity analysis across discount rates and terminal growth rates.
8. Generate clean charts using Matplotlib.
9. Summarize the findings in an investment research memo.

Important methodology caveat: `operating_profit` is the reported net operating profit / operating profit line used in the dataset. It is treated as **Operating profit / EBIT proxy** for first-pass analysis, not adjusted EBIT.

## 6. Key Outputs

Key output files:

- `output/financial_analysis_output.csv`
- `output/price_analysis_output.csv`
- `output/dcf_model_output.csv`
- `output/dcf_sensitivity_output.csv`
- `output/charts/`
- `report/investment_memo.md`

Generated charts include:

- Revenue and net income growth index
- Profit margins
- ROE and ROA
- Debt and cash
- Stock price
- Drawdown
- DCF sensitivity

## 7. Main Findings

Based on the current first-pass analysis:

- Revenue CAGR 2021-2025: **18.42%**
- Net income CAGR 2021-2025: **20.38%**
- Latest ROE using average equity: **28.27%**
- Cumulative stock return: **61.30%**
- Maximum drawdown: **-43.62%**
- First-pass DCF equity value: **74,768.137 billion VND**
- DCF sensitivity equity value range: **54,422.368 to 115,249.855 billion VND**

These findings are based on the current project outputs and should be treated as a first-pass analytical view.

## 8. Limitations

This is a first-pass valuation project, not a final investment recommendation.

Important items still requiring refinement:

- Tax rate
- WACC
- D&A
- Working capital
- Share count and value per share
- Comparable company analysis
- Operating profit / EBIT proxy normalization
- Detailed source review and model audit

The DCF uses temporary placeholders because `tax_rate`, `depreciation_amortization_as_pct_revenue`, and `working_capital_as_pct_revenue` are currently marked as `TBD` in `data/assumptions_fpt.csv`. It should not be treated as a final valuation.

## 9. How to Run

From the repository root, install dependencies:

```bash
pip install -r requirements.txt
```

Run the full workflow:

```bash
python run_all.py
```

Or run individual scripts from the repository root:

```bash
python 01_fpt_valuation/notebooks/financial_analysis.py
python 01_fpt_valuation/notebooks/price_analysis_template.py
python 01_fpt_valuation/notebooks/dcf_model.py
python 01_fpt_valuation/notebooks/create_charts.py
```

## 10. Skills Demonstrated

- Financial statement data extraction and structuring
- Source logging and data documentation
- Python data analysis with pandas and NumPy
- Finance-aware validation checks
- Financial ratio analysis with average-balance ROA and ROE where possible
- Stock return and drawdown analysis
- DCF modeling logic
- Sensitivity analysis
- Chart generation with Matplotlib
- Investment memo writing
- Professional project organization for a finance portfolio
