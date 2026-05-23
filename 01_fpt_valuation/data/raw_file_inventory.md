# Raw File Inventory

This inventory lists the current raw source files available for the FPT valuation project. It identifies how each file should be used before any data extraction begins.

Do not extract numbers in this file. Do not fabricate missing data.

| File name | Folder location | Document type | Fiscal year | Entity | How it should be used | Source status |
|---|---|---|---|---|---|---|
| `annual_report_2021.pdf` | `01_fpt_valuation/data/raw/reports/fpt_corporation/` | Annual report | 2021 | FPT Corporation | Use for historical company overview, segment context, management discussion, and 2021 financial statement references. | Primary valuation source |
| `annual_report_2022.pdf` | `01_fpt_valuation/data/raw/reports/fpt_corporation/` | Annual report | 2022 | FPT Corporation | Use for historical company overview, segment context, management discussion, and 2022 financial statement references. | Primary valuation source |
| `annual_report_2023.pdf` | `01_fpt_valuation/data/raw/reports/fpt_corporation/` | Annual report | 2023 | FPT Corporation | Use for historical company overview, segment context, management discussion, and 2023 financial statement references. | Primary valuation source |
| `annual_report_2024.pdf` | `01_fpt_valuation/data/raw/reports/fpt_corporation/` | Annual report | 2024 | FPT Corporation | Use for historical company overview, segment context, management discussion, and 2024 financial statement references. | Primary valuation source |
| `annual_report_2025.pdf` | `01_fpt_valuation/data/raw/reports/fpt_corporation/` | Annual report | 2025 | FPT Corporation | Use for historical company overview, segment context, management discussion, and 2025 financial statement references. | Primary valuation source |
| `audited_financial_statements_2025.pdf` | `01_fpt_valuation/data/raw/reports/fpt_corporation/` | Audited consolidated financial statements | 2025 | FPT Corporation | Use as the primary audited source for 2025 consolidated financial statement line items and notes. | Primary valuation source |
| `FPT_HOSE_202101_202512_tong_hop.xlsx` | `01_fpt_valuation/data/market_data/` | Market price data | 2021-2025 | Market Data | Use for daily closing price, trading volume, return analysis, volatility, drawdown, and market price reference. | Primary valuation source |

## Notes

- FPT Corporation files are primary sources for the parent-company valuation project.
- Market data should be used for price analysis and market-based valuation context.
- FPT Telecom files, if added later, should be treated as subsidiary or reference-only material unless the project scope changes.
- Every extracted number should be recorded in `source_log_template.csv` or a working `source_log.csv`.
- Units, fiscal years, page numbers, and URLs should be documented during extraction.
