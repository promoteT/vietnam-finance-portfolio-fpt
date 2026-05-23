# FPT Corporation First-Pass Investment Research Memo

This memo is a first-pass equity research draft for the **FPT Valuation & Investment Research** project. It is prepared before completing a DCF valuation, comparable company analysis, or final investment recommendation.

The analysis below uses only the current project files:

- `01_fpt_valuation/data/financial_statements_fpt.csv`
- `01_fpt_valuation/output/financial_analysis_output.csv`
- `01_fpt_valuation/output/price_analysis_output.csv`
- `01_fpt_valuation/output/charts/`

All financial statement values are in **billion VND** unless otherwise stated.

## 1. Executive Summary

FPT Corporation delivered strong financial growth over the 2021-2025 period based on the current extracted dataset. Revenue increased from **35,657.263 billion VND in 2021** to **70,112.825 billion VND in 2025**, representing a **2021-2025 revenue CAGR of 18.42%**. Net income increased from **5,349.301 billion VND** to **11,232.339 billion VND**, representing a **net income CAGR of 20.38%**.

Profitability remained resilient across the period. In 2025, gross margin was **36.92%**, operating margin was **18.47%**, and net margin was **16.02%**. ROE was **25.68%** in 2025.

The stock price data covers **1,153 trading days** from **2021-01-04 to 2025-11-28**. Over this period, the closing price increased from **60.20** to **97.10** in the source workbook's price unit, producing a cumulative return of **61.30%**. Maximum drawdown during the period was **-43.62%**.

This is not a final buy, hold, or sell recommendation. The next major workstream is to complete a DCF model, comparable company analysis, sensitivity analysis, and source review.

## 2. Company Overview

This memo covers FPT Corporation using consolidated financial statement data and FPT/HOSE market price data already stored in the project repository.

At this stage, the memo does not add business facts beyond the available project files. The current dataset supports financial trend analysis, profitability review, leverage review, cash flow analysis, and historical stock price performance analysis.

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

| Year | Gross margin | Operating margin | Net margin | ROE | ROA |
|---|---:|---:|---:|---:|---:|
| 2021 | 38.23% | 17.47% | 15.00% | 24.98% | 9.96% |
| 2022 | 39.01% | 17.24% | 14.75% | 25.60% | 12.57% |
| 2023 | 38.62% | 17.32% | 14.80% | 26.02% | 12.92% |
| 2024 | 37.71% | 17.54% | 15.00% | 26.39% | 13.09% |
| 2025 | 36.92% | 18.47% | 16.02% | 25.68% | 12.74% |

The 2025 operating margin and net margin were the highest in the current five-year dataset. ROE remained above **24%** in each year from 2021 to 2025.

Important caveat: `operating_profit` currently uses net operating profit from FPT's financial statements. It is not yet adjusted EBIT.

![Margins](../output/charts/margins.png)

![ROE and ROA](../output/charts/roe_roa.png)

## 5. Balance Sheet and Cash Flow Analysis

Total assets increased from **53,697.941 billion VND in 2021** to **88,141.992 billion VND in 2025**. Total equity increased from **21,417.985 billion VND** to **43,748.041 billion VND**.

Debt-to-equity improved materially from **93.83% in 2021** to **48.17% in 2025**, although total debt increased in 2025 after declining from the 2021 level in 2022.

| Year | Total debt | Cash | Debt-to-equity | Cash-to-debt | Free cash flow |
|---|---:|---:|---:|---:|---:|
| 2021 | 20,095.750 | 5,417.845 | 93.83% | 26.96% | 2,928.692 |
| 2022 | 12,382.175 | 6,440.177 | 48.83% | 52.01% | 1,838.589 |
| 2023 | 14,045.969 | 8,279.157 | 46.92% | 58.94% | 5,538.844 |
| 2024 | 14,947.354 | 9,315.440 | 41.84% | 62.32% | 8,428.465 |
| 2025 | 21,073.487 | 10,522.106 | 48.17% | 49.93% | 5,038.125 |

Free cash flow was positive in every year in the dataset. It peaked in 2024 at **8,428.465 billion VND** before declining to **5,038.125 billion VND** in 2025.

Important caveats: `total_debt` is calculated as short-term borrowings and finance lease liabilities plus long-term borrowings and finance lease liabilities. `capex` is recorded as a negative cash outflow, so `free_cash_flow` is calculated as `operating_cash_flow + capex`.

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

![Cumulative return](../output/charts/cumulative_return.png)

## 7. Key Investment Strengths

- Consistent revenue growth from 2021 to 2025.
- Net income grew faster than revenue over the full period, with a 2021-2025 CAGR of **20.38%**.
- Margins remained stable, and 2025 net margin reached **16.02%**.
- ROE remained above **24%** in every year in the dataset.
- Free cash flow was positive in every year from 2021 to 2025.
- Cash increased from **5,417.845 billion VND** in 2021 to **10,522.106 billion VND** in 2025.

## 8. Key Risks

- Revenue growth slowed to **11.56% in 2025**, below the growth rates reported in 2022-2024.
- Free cash flow declined from **8,428.465 billion VND in 2024** to **5,038.125 billion VND in 2025**.
- Total debt increased to **21,073.487 billion VND in 2025**, the highest level in the current dataset.
- The stock experienced a maximum drawdown of **-43.62%** during the observed period.
- Current operating profit is not yet adjusted EBIT, so valuation work may require normalization.
- The dataset is first-pass and should be manually reviewed against source documents before final modeling.

## 9. Valuation Work Still Needed

Before forming a final investment view, the project still needs:

- DCF forecast assumptions for revenue growth, margins, working capital, capex, and tax rate.
- WACC estimation.
- Terminal value calculation.
- Comparable company peer set and trading multiples.
- Sensitivity analysis for WACC, terminal growth, revenue growth, and margin assumptions.
- Review of whether net operating profit should be adjusted into EBIT.
- Review of total debt, cash, and non-operating assets for the equity value bridge.
- Reconciliation of free cash flow to a valuation-ready free cash flow to firm calculation.

## 10. Preliminary View

The first-pass data shows a company with strong historical growth, resilient profitability, high ROE, positive free cash flow, and meaningful stock price appreciation over the available market data period.

However, this memo is intentionally pre-valuation. A final buy, hold, or sell recommendation should not be made until the DCF model, comparable company analysis, sensitivity analysis, and source review are complete.

Preliminary research stance: **financial profile appears strong, but valuation conclusion is pending**.
