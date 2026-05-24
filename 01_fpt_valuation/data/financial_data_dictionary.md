# FPT Financial Data Dictionary

This data dictionary explains the columns in `financial_statements_fpt.csv`.

All values are in **billion VND** unless otherwise stated. The dataset is a first-pass extraction from FPT Corporation annual reports and consolidated financial statements. Do not treat it as final until each item is reviewed against the source documents and source log.

## Column Definitions

| Column | Definition | Unit | Source type | How it is used in valuation | Important caveats |
|---|---|---|---|---|---|
| `year` | Fiscal year for the financial data. | Year | Annual report / consolidated financial statements | Used to organize historical trends and build forecast periods. | Must be consistent across the financial dataset, source log, and valuation model. |
| `revenue` | Net revenue from sales of goods and rendering of services. | Billion VND | Consolidated income statement | Used as the main top-line driver for revenue growth, margin analysis, and forecast assumptions. | Confirm whether using net revenue or total reported revenue when comparing with other sources. |
| `gross_profit` | Gross profit after deducting cost of goods sold and services rendered from net revenue. | Billion VND | Consolidated income statement | Used to calculate gross margin and analyze cost structure. | Gross margin should be reviewed for consistency with business segment mix and accounting presentation. |
| `operating_profit` | Reported net operating profit / operating profit line used in the FPT dataset. | Billion VND | Consolidated income statement | Used to calculate operating margin and as an EBIT-like proxy for first-pass DCF forecasting. | Treat as **Operating profit / EBIT proxy** only. It is not adjusted EBIT unless separately reconciled to the source statements and normalized for valuation. |
| `net_income` | Profit after tax for the year. | Billion VND | Consolidated income statement | Used to analyze profitability, net margin, earnings growth, ROE, and retained earnings links. | This is total profit after tax, not necessarily profit attributable only to parent-company shareholders. |
| `total_assets` | Total assets at fiscal year-end. | Billion VND | Consolidated balance sheet | Used to analyze scale, asset growth, ROA, and balance sheet strength. | ROA now uses average total assets where a prior-year balance is available. The first year may be unavailable because the prior-year balance is not in the working dataset. |
| `total_equity` | Total owners' equity at fiscal year-end. | Billion VND | Consolidated balance sheet | Used to calculate leverage, ROE, capital structure, and balance sheet strength. | ROE now uses average total equity where a prior-year balance is available. The first year may be unavailable because the prior-year balance is not in the working dataset. May include non-controlling interests depending on the consolidated statement presentation. |
| `total_debt` | Interest-bearing debt estimate based on borrowings and finance lease liabilities. | Billion VND | Consolidated balance sheet; calculated field | Used to estimate net debt, leverage, capital structure, and equity value bridge in DCF. | Calculated as short-term borrowings and finance lease liabilities plus long-term borrowings and finance lease liabilities. Review against notes before final valuation. |
| `cash` | Cash and cash equivalents at fiscal year-end. | Billion VND | Consolidated balance sheet / cash flow statement | Used to calculate net debt and support liquidity analysis. | Does not include all short-term financial investments unless explicitly reclassified in later analysis. |
| `operating_cash_flow` | Net cash inflow from operating activities. | Billion VND | Consolidated cash flow statement | Used to assess cash conversion and calculate free cash flow. | Review working capital movements and one-off items before using in normalized valuation. |
| `capex` | Cash paid to purchase fixed assets and other long-term assets. | Billion VND | Consolidated cash flow statement | Used to calculate free cash flow and assess reinvestment needs. | Recorded as a negative cash outflow. Keep the sign convention consistent across analysis and valuation. |
| `free_cash_flow` | First-pass free cash flow calculation based on operating cash flow and capex. | Billion VND | Calculated from sourced cash flow items | Used as an initial cash flow metric for DCF preparation and historical cash generation analysis. | Calculated as `operating_cash_flow + capex` because capex is negative. This is not yet a fully adjusted free cash flow to firm calculation. |

## General Caveats

- All values are in billion VND unless otherwise stated.
- The dataset is intended for analysis and model preparation, not as a final audited model input.
- Source references should be checked in `source_log_fpt.csv`.
- `source_log_fpt_v2.csv` provides the more detailed audit trail, including local source paths, statement/table names, units, and verification notes.
- Any later adjustments should be documented clearly in the source log or model notes.
- Do not mix VND, thousand VND, million VND, and billion VND without documenting conversions.
- ROA and ROE use average balance denominators where possible; first-year values may be blank when no prior-year balance is available.
