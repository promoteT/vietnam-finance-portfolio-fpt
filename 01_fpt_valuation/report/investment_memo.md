# FPT Corporation First-Pass Investment Research Memo

This memo is a first-pass equity research draft for the **FPT Valuation & Investment Research** project. It uses the current project datasets, generated outputs, and charts. It is not a final valuation and does not provide a buy, hold, or sell recommendation.

The analysis below uses only the current project files:

- `01_fpt_valuation/data/financial_statements_fpt.csv`
- `01_fpt_valuation/output/financial_analysis_output.csv`
- `01_fpt_valuation/output/price_analysis_output.csv`
- `01_fpt_valuation/output/dcf_model_output.csv`
- `01_fpt_valuation/output/dcf_sensitivity_output.csv`
- `01_fpt_valuation/data/assumptions_fpt.csv`
- `01_fpt_valuation/output/charts/`

All financial statement values are in **billion VND** unless otherwise stated.

## 1. Executive Summary

FPT Corporation delivered strong financial growth over the 2021-2025 period based on the current extracted dataset. Revenue increased from **35,657.263 billion VND in 2021** to **70,112.825 billion VND in 2025**, representing a **2021-2025 revenue CAGR of 18.42%**. Net income increased from **5,349.301 billion VND** to **11,232.339 billion VND**, representing a **net income CAGR of 20.38%**.

Profitability remained resilient across the period. In 2025, gross margin was **36.92%**, operating margin was **18.47%**, and net margin was **16.02%**. ROE using average equity was **28.27%** in 2025.

The stock price data covers **1,153 trading days** from **2021-01-04 to 2025-11-28**. Over this period, the closing price increased from **60.20** to **97.10** in the source workbook's price unit, producing a cumulative return of **61.30%**. Maximum drawdown during the period was **-43.62%**.

The first-pass simplified DCF produces an enterprise value of **85,319.518 billion VND** and an equity value of **74,768.137 billion VND**. The sensitivity range is **54,422.368 to 115,249.855 billion VND**. These outputs remain preliminary because tax rate, D&A, working capital, WACC, share count, and comparable-company analysis still need refinement.

## 2. Company Overview

This memo covers FPT Corporation using consolidated financial statement data and FPT/HOSE market price data already stored in the project repository.

At this stage, the memo does not add business facts beyond the available project files. The current dataset supports financial trend analysis, profitability review, leverage review, cash flow analysis, historical stock price performance analysis, and a first-pass simplified DCF.

## 3. Business Performance 2021-2025

Revenue grew every year from 2021 to 2025:

| Year | Revenue | Net income | Revenue growth | Net income growth |
|---|---:|---:|---:|---:|
| 2021 | 35,657.263 | 5,349.301 | N/A | N/A |
| 2022 | 44,009.528 | 6,491.343 | 23.42% | 21.35% |
| 2023 | 52,617.901 | 7,788.050 | 19.56% | 19.98% |
| 2024 | 62,848.794 | 9,427.423 | 19.44% | 21.05% |
| 2025 | 70,112.825 | 11,232.339 | 11.56% | 19.15% |

Revenue growth slowed in 2025 relative to 2022-2024, but net income growth remained stronger than revenue growth in 2025.

![Revenue and net income](../output/charts/revenue_and_net_income.png)

## 4. Profitability Analysis

FPT's margins were stable across the review period, with gross margin ranging from **36.92% to 39.01%** and net margin ranging from **14.75% to 16.02%**.

ROA and ROE now use average balance denominators where prior-year balances are available. The 2021 ROA and ROE values are left unavailable because the project dataset does not include 2020 balances.

| Year | Gross margin | Operating margin | Net margin | ROE | ROA |
|---|---:|---:|---:|---:|---:|
| 2021 | 38.23% | 17.47% | 15.00% | N/A | N/A |
| 2022 | 39.01% | 17.24% | 14.75% | 27.76% | 12.32% |
| 2023 | 38.62% | 17.32% | 14.80% | 28.17% | 13.92% |
| 2024 | 37.71% | 17.54% | 15.00% | 28.72% | 14.25% |
| 2025 | 36.92% | 18.47% | 16.02% | 28.27% | 14.03% |

The 2025 operating margin and net margin were the highest in the current five-year dataset. ROE remained above **27%** from 2022 to 2025 using average equity.

Important caveat: `operating_profit` currently uses the reported net operating profit / operating profit line in the FPT dataset. It is treated as **Operating profit / EBIT proxy** for first-pass analysis, not adjusted EBIT.

![Margins](../output/charts/margins.png)

![ROE and ROA](../output/charts/roe_roa.png)

## 5. Balance Sheet and Cash Flow Analysis

Total assets increased from **53,697.941 billion VND in 2021** to **88,141.992 billion VND in 2025**. Total equity increased from **21,417.985 billion VND** to **43,748.041 billion VND**.

Debt-to-equity improved from **93.83% in 2021** to **48.17% in 2025**, although total debt increased in 2025 after declining from the 2021 level in 2022.

| Year | Total debt | Cash | Debt-to-equity | Cash-to-debt | Free cash flow |
|---|---:|---:|---:|---:|---:|
| 2021 | 20,095.750 | 5,417.845 | 93.83% | 26.96% | 2,928.692 |
| 2022 | 12,382.175 | 6,440.177 | 48.83% | 52.01% | 1,838.589 |
| 2023 | 14,045.969 | 8,279.157 | 46.92% | 58.94% | 5,538.844 |
| 2024 | 14,947.354 | 9,315.440 | 41.84% | 62.32% | 8,428.465 |
| 2025 | 21,073.487 | 10,522.106 | 48.17% | 49.93% | 5,038.125 |

Free cash flow was positive in every year in the dataset. It peaked in 2024 at **8,428.465 billion VND** before declining to **5,038.125 billion VND** in 2025.

Important caveats: `total_debt` is calculated as short-term borrowings and finance lease liabilities plus long-term borrowings and finance lease liabilities. `capex` is recorded as a negative cash outflow, so historical `free_cash_flow` is calculated as `operating_cash_flow + capex`.

![Debt and cash](../output/charts/debt_and_cash.png)

## 6. Stock Price Performance

The current price analysis output covers **2021-01-04 to 2025-11-28**. The first close price in the dataset was **60.20**, and the latest close price was **97.10**.

Key price analysis outputs:

- Trading-day rows: **1,153**
- Cumulative return: **61.30%**
- Maximum drawdown: **-43.62%**
- Latest 30-day volatility: **38.84%**

The price dataset uses the workbook column `Giá đóng cửa (nghìn VNĐ)`, so the close price is in thousand VND unless later converted.

![Stock price](../output/charts/stock_price.png)

![Drawdown](../output/charts/drawdown.png)

## 7. Key Investment Strengths

- Consistent revenue growth from 2021 to 2025.
- Net income grew faster than revenue over the full period, with a 2021-2025 CAGR of **20.38%**.
- Margins remained stable, and 2025 net margin reached **16.02%**.
- ROE using average equity remained above **27%** from 2022 to 2025.
- Free cash flow was positive in every year from 2021 to 2025.
- Cash increased from **5,417.845 billion VND** in 2021 to **10,522.106 billion VND** in 2025.

## 8. Key Risks

- Revenue growth slowed to **11.56% in 2025**, below the growth rates reported in 2022-2024.
- Free cash flow declined from **8,428.465 billion VND in 2024** to **5,038.125 billion VND in 2025**.
- Total debt increased to **21,073.487 billion VND in 2025**, the highest level in the current dataset.
- The stock experienced a maximum drawdown of **-43.62%** during the observed period.
- Current operating profit is an EBIT-like proxy, not adjusted EBIT, so valuation work may require normalization.
- The dataset is first-pass and should be manually reviewed against source documents before final modeling.

## 9. First-Pass DCF Valuation

The project includes a first-pass simplified DCF model. This model is useful as an early valuation framework, but it should not be treated as a final valuation.

### Forecast Period

The explicit forecast period is **2026 to 2030**, based on `assumptions_fpt.csv`.

### Key Assumptions

| Assumption | Base case |
|---|---:|
| Revenue growth | 12% |
| Operating profit / EBIT proxy margin | 18% |
| Temporary tax rate | 20% |
| Temporary D&A as % of revenue | 0% |
| Capex as % of revenue | 7% |
| Temporary working capital investment as % of revenue growth | 0% |
| Terminal growth rate | 3% |
| Discount rate | 12% |

The model uses 2025 as the latest historical year. It forecasts revenue using the base-case revenue growth assumption, estimates operating profit using the operating profit / EBIT proxy margin, applies tax, and calculates FCFF as:

```text
FCFF = NOPAT + D&A - capex - working capital investment
```

### Temporary Assumption Warnings

The model uses a **temporary 20% tax rate** because `tax_rate` is currently marked as `TBD` in `assumptions_fpt.csv`.

The model also uses **0% D&A** and **0% working capital investment** because `depreciation_amortization_as_pct_revenue` and `working_capital_as_pct_revenue` are marked as `TBD`. These are placeholders only. They are not company guidance and should be replaced with sourced assumptions before treating the DCF as valuation-ready.

### Base-Case Valuation Output

| Valuation item | Value |
|---|---:|
| Base-case enterprise value | 85,319.518 billion VND |
| Base-case equity value | 74,768.137 billion VND |

The equity value is calculated as enterprise value plus cash minus total debt, using the latest historical cash and total debt values from the dataset.

### Sensitivity Analysis Summary

The first-pass sensitivity analysis tests discount rates of **10%**, **12%**, and **14%**, and terminal growth rates of **2%**, **3%**, and **4%**.

| Sensitivity output | Equity value |
|---|---:|
| Lowest sensitivity equity value | 54,422.368 billion VND |
| Base-case equity value | 74,768.137 billion VND |
| Highest sensitivity equity value | 115,249.855 billion VND |

![DCF sensitivity](../output/charts/dcf_sensitivity.png)

The sensitivity range is wide, which is expected for an early-stage DCF where the discount rate, terminal growth, tax rate, D&A, working capital, and share count still need refinement.

### Important Limitations

- This is a first-pass simplified DCF, not a final valuation.
- WACC has not been fully calculated; the discount rate is a placeholder assumption.
- The tax rate is temporary because `tax_rate` is still `TBD`.
- D&A is temporarily set to 0% of revenue because the assumption is still `TBD`.
- Working capital investment is temporarily set to 0% of revenue growth because the assumption is still `TBD`.
- Operating profit is a reported operating profit / EBIT proxy, not adjusted EBIT.
- Share count is not yet included, so the model does not produce an implied value per share.
- Comparable company analysis is still needed to cross-check the DCF output.

## 10. Valuation Work Still Needed

Before forming a final investment view, the project still needs:

- Refinement of DCF forecast assumptions for revenue growth, margins, working capital, capex, D&A, and tax rate.
- WACC estimation to replace the placeholder discount rate.
- Terminal value review.
- Comparable company peer set and trading multiples.
- Expanded sensitivity analysis for WACC, terminal growth, revenue growth, and margin assumptions.
- Review of whether reported operating profit should be adjusted into normalized EBIT.
- Review of total debt, cash, and non-operating assets for the equity value bridge.
- Reconciliation of historical free cash flow to a valuation-ready free cash flow to firm calculation.
- Share-count review to estimate implied value per share.

## 11. Preliminary View

The first-pass data shows a company with strong historical growth, resilient profitability, high average-balance ROE, positive free cash flow, and meaningful stock price appreciation over the available market data period.

However, the current valuation work is still simplified. A final buy, hold, or sell recommendation should not be made until the DCF model is refined, comparable company analysis is completed, sensitivity analysis is expanded, and source review is complete.

Preliminary research stance: **financial profile appears strong, but final valuation conclusion is pending**.
