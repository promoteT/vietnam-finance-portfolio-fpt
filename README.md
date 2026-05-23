# Vietnam Finance Portfolio

## 1. Portfolio Title

**Vietnam Finance Portfolio** is a personal finance and equity research portfolio built for finance, equity research, financial analyst, investment analysis, and consulting-related roles.

This repository is a learning and portfolio project. It is not investment advice and does not provide buy, hold, or sell recommendations.

## 2. Purpose

The purpose of this portfolio is to demonstrate practical finance skills through structured, reproducible projects. The work is designed to show how financial data can be collected, cleaned, analyzed, modeled, visualized, and summarized in a professional investment research format.

This portfolio is suitable for GitHub, LinkedIn, and job applications.

## 3. Featured Project

### FPT Valuation & Investment Research

Folder: `01_fpt_valuation/`

The first featured project is a first-pass valuation and investment research project for FPT Corporation.

The project includes:

- Financial statement dataset for 2021-2025
- Stock price dataset for 2021-2025
- Financial analysis using Python
- Stock return and drawdown analysis
- Chart generation
- First-pass DCF model
- DCF sensitivity analysis
- Investment research memo

Key first-pass findings:

- Revenue CAGR 2021-2025: **18.42%**
- Net income CAGR 2021-2025: **20.38%**
- Latest ROE: **25.68%**
- Cumulative stock return: **61.30%**
- Maximum drawdown: **-43.62%**
- First-pass DCF equity value: **74,768.137 billion VND**
- DCF sensitivity equity value range: **54,422.368 to 115,249.855 billion VND**

These figures are based on the current project outputs and should be treated as first-pass analytical results, not final valuation conclusions.

## 4. Skills Demonstrated

- Financial statement extraction and organization
- Source logging and data documentation
- Python data analysis with pandas and NumPy
- Financial ratio analysis
- Stock return, volatility, and drawdown analysis
- DCF modeling logic
- Sensitivity analysis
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
├── docs/
├── requirements.txt
└── README.md
```

## 6. How to Review This Portfolio

Recommended review path:

1. Start with `01_fpt_valuation/README.md` for the project overview.
2. Review the cleaned datasets in `01_fpt_valuation/data/`.
3. Review the Python scripts in `01_fpt_valuation/notebooks/`.
4. Review the generated outputs in `01_fpt_valuation/output/`.
5. Review the investment memo in `01_fpt_valuation/report/investment_memo_template.md`.

To run the analysis locally:

```bash
pip install -r requirements.txt
python 01_fpt_valuation/notebooks/financial_analysis.py
python 01_fpt_valuation/notebooks/price_analysis_template.py
python 01_fpt_valuation/notebooks/dcf_model.py
python 01_fpt_valuation/notebooks/create_charts.py
```

## 7. Current Status

The FPT project currently has:

- Clean working financial dataset
- Clean working market price dataset
- Financial analysis output
- Price analysis output
- First-pass DCF output
- DCF sensitivity output
- Generated charts
- First-pass investment research memo

The project is still a first-pass valuation. The DCF model uses simplified assumptions and should not be interpreted as final investment advice.

## 8. Next Planned Improvements

Planned improvements include:

- Refine tax rate, WACC, D&A, working capital, and share count assumptions.
- Add comparable company analysis.
- Add implied value per share.
- Improve DCF forecast detail.
- Expand investment memo discussion after model refinement.
- Add more Vietnam equity research projects later.
