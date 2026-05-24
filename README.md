# Vietnam Finance Portfolio

## 1. Portfolio Title

**Vietnam Finance Portfolio** is a personal finance and equity research portfolio built for finance, equity research, financial analyst, investment analysis, and consulting-related roles.

This repository is a learning and portfolio project. It is not investment advice and does not provide buy, hold, or sell recommendations.

## 2. Purpose

The portfolio demonstrates a practical research workflow: collect source files, structure financial and market data, run reproducible Python analysis, build valuation outputs, visualize findings, and summarize the work in a professional investment memo.

## 3. Featured Project

### FPT Valuation & Investment Research

Folder: `01_fpt_valuation/`

The first featured project is a first-pass valuation and investment research project for FPT Corporation. It includes:

- Financial statement dataset for 2021-2025
- Stock price dataset for 2021-2025
- Financial analysis using Python
- Stock return, volatility, and drawdown analysis
- Chart generation with Matplotlib
- First-pass DCF model using FCFF = NOPAT + D&A - capex - working capital investment
- DCF sensitivity analysis and sensitivity chart
- Source logs and data dictionaries
- Investment research memo

Key first-pass findings:

- Revenue CAGR 2021-2025: **18.42%**
- Net income CAGR 2021-2025: **20.38%**
- Latest ROE using average equity: **28.27%**
- Cumulative stock return: **61.30%**
- Maximum drawdown: **-43.62%**
- First-pass DCF equity value: **74,768.137 billion VND**
- DCF sensitivity equity value range: **54,422.368 to 115,249.855 billion VND**

These figures are based on the current project outputs and should be treated as first-pass analytical results, not final valuation conclusions.

## 4. Skills Demonstrated

- Financial statement extraction and organization
- Source logging and data documentation
- Python data analysis with pandas and NumPy
- Finance-aware validation checks
- Financial ratio analysis using average-balance ROE and ROA where possible
- Stock return, volatility, and drawdown analysis
- DCF modeling logic and sensitivity analysis
- Chart generation with Matplotlib
- Investment memo writing
- Professional repository organization

## 5. Repository Structure

```text
vietnam-finance-portfolio/
├── 01_fpt_valuation/
│   ├── data/
│   ├── dashboard/
│   ├── model/
│   ├── notebooks/
│   ├── output/
│   └── report/
├── audits/
├── docs/
├── requirements.txt
├── run_all.py
└── README.md
```

## 6. How to Review This Portfolio

Recommended review path:

1. Start with `01_fpt_valuation/README.md` for the project overview.
2. Review the cleaned datasets and data dictionaries in `01_fpt_valuation/data/`.
3. Review the source traceability files, especially `01_fpt_valuation/data/source_log_fpt_v2.csv`.
4. Review the Python scripts in `01_fpt_valuation/notebooks/`.
5. Review the generated outputs in `01_fpt_valuation/output/`.
6. Review the investment memo in `01_fpt_valuation/report/investment_memo.md`.

To run the full analysis locally:

```bash
pip install -r requirements.txt
python run_all.py
```

Individual scripts can also be run from the repository root:

```bash
python 01_fpt_valuation/notebooks/financial_analysis.py
python 01_fpt_valuation/notebooks/price_analysis_template.py
python 01_fpt_valuation/notebooks/dcf_model.py
python 01_fpt_valuation/notebooks/create_charts.py
```

## 7. Current Status

The FPT project currently has clean working datasets, regenerated analysis outputs, first-pass DCF outputs, DCF sensitivity analysis, generated charts, source logs, and a first-pass investment memo.

The project remains a first-pass valuation. Operating profit is treated as a reported operating profit / EBIT proxy, not adjusted EBIT. The DCF still depends on temporary placeholders for tax rate, D&A, working capital, WACC, share count, and comparable-company validation.

## 8. Next Planned Improvements

Planned improvements include:

- Extract and verify tax expense, D&A, and working capital inputs from source documents.
- Build a full WACC calculation.
- Add share count and implied value per share.
- Add comparable company analysis.
- Expand DCF scenarios beyond discount rate and terminal growth.
- Add more Vietnam equity research projects later.
