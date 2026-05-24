# FPT Data Sourcing Guide

This guide explains how to collect and document data for the **FPT Valuation & Investment Research** project. It is intended to help keep the model accurate, transparent, and easy for a reviewer to audit.

Do not add real numbers unless they come from a clear source. Do not fabricate FPT financial or stock price data.

## 1. Official And Reliable Sources

Use reliable public sources when collecting data for the project.

Recommended sources:

- FPT Investor Relations annual reports
- FPT financial reports
- FPT stock information page
- HOSE, the Ho Chi Minh Stock Exchange
- Reliable Vietnam stock data providers
- Audited financial statements
- Company investor presentations, if available

When possible, prioritize official company filings and audited reports over secondary sources.

## 2. Data To Collect

### Financial Statement Data

Collect annual historical data for:

- Annual revenue
- Gross profit
- Operating profit
- Net income
- Total assets
- Total equity
- Total debt
- Cash
- Operating cash flow
- Capital expenditure
- Free cash flow

If free cash flow is not directly reported, calculate it consistently:

```text
Free Cash Flow = Operating Cash Flow - Capital Expenditure
```

Document the formula and sign convention used.

### Stock Price Data

Collect daily historical market data for:

- Daily closing price
- Daily trading volume

Make sure the price data covers a clear date range and comes from a reliable market source.

### Assumption Data

Collect or document assumptions for:

- Forecast revenue growth
- Gross margin
- Operating margin
- Tax rate
- Depreciation and amortization
- Capital expenditure
- Working capital
- WACC inputs
- Terminal growth rate
- Comparable company multiples

Each assumption should have a source, historical basis, or clear explanation.

## 3. How To Input Data Into CSV Templates

Template files are reusable structure files. Keep them unchanged so the project always has a clean starting point.

The `*_fpt.csv` files are the real working files for this project:

- `financial_statements_fpt.csv`
- `price_data_fpt.csv`
- `assumptions_fpt.csv`
- `source_log_fpt.csv`
- `source_log_fpt_v2.csv`

Enter real sourced FPT data into the `*_fpt.csv` files only. Do not add real data directly to the template files.

Raw source PDFs and Excel files should not be edited manually. Use them as source documents, then record extracted values in the working CSV files and document sources in `source_log_fpt.csv` or the more detailed `source_log_fpt_v2.csv`.

### `financial_statements_template.csv`

Use this file for annual historical financial statement data.

Required columns:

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

Input one row per fiscal year. Use consistent units across all financial columns, such as VND billion. Do not mix units unless clearly documented.

Recommended workflow:

1. Make a copy named `financial_statements.csv`.
2. Replace placeholder values with sourced historical data.
3. Keep the original template unchanged.
4. Record source notes in the Excel model or a separate source log.

### `price_data_template.csv`

Use this file for daily historical share price data.

Required columns:

- `date`
- `close_price`
- `volume`

Input one row per trading day. Use a consistent date format, preferably:

```text
YYYY-MM-DD
```

Recommended workflow:

1. Make a copy named `price_data.csv` or update the template only after saving a backup.
2. Replace placeholder values with real daily price and volume data.
3. Confirm that dates are sorted from oldest to newest.
4. Use the file with the Python price analysis script.

### `assumptions_template.csv`

Use this file to document model assumptions.

Required columns:

- `assumption`
- `value`
- `unit`
- `explanation`

Each row should contain one assumption. The explanation should describe why the assumption is reasonable and where it came from.

Example assumption categories:

- Revenue growth
- Gross margin
- Operating margin
- Tax rate
- WACC
- Terminal growth rate
- Capex as a percentage of revenue
- Working capital days

Use placeholders until assumptions are supported by historical data, company guidance, analyst commentary, or clearly documented reasoning.

## 4. Data Quality Checks

Before using the data in analysis or valuation, review these checks:

- Revenue should be positive.
- Total assets should be greater than or equal to total equity.
- Cash flow signs should be reviewed carefully.
- Capital expenditure sign convention should be consistent.
- Dates should be consistent and properly formatted.
- Units should be clearly stated.
- No unsourced numbers should be used.
- Historical years should be in chronological order.
- Price data should not contain duplicate dates.
- Blank cells should be explained or filled before final analysis.
- Calculated free cash flow should reconcile with operating cash flow and capex.

If a check fails, do not hide the issue. Investigate the source, formula, or unit convention.

## 5. Citation Rules

Every number used in the project should have a source.

Record the following whenever possible:

- Source name
- Report year
- Page number
- URL
- Date accessed
- Unit used
- Notes on any calculation or adjustment

Good citation examples:

```text
Source: FPT Annual Report, year, page number, URL, accessed date
Source: FPT Financial Report, reporting period, page number, URL, accessed date
Source: HOSE or stock data provider, date range, URL, accessed date
```

Do not mix VND, thousand VND, million VND, and billion VND without documenting units. If converting units, record the original unit and the converted unit.

## 6. Source Log Template

Use `source_log_template.csv` to record the source for each important number used in the project.

Recommended workflow:

1. Copy `source_log_template.csv` and rename the working file to `source_log.csv`.
2. Record the source for each important financial statement item, market data item, and valuation assumption.
3. Include the report year and page number when possible.
4. Include the URL for online sources.
5. Use consistent fiscal years across the source log, financial statement data, and model.
6. Never use unsourced numbers in the final model.

The source log should make it easy for another person to trace a number from the Excel model back to the original report, filing, or data provider.

## 7. Improved Source Log

Use `source_log_fpt_v2.csv` as the preferred audit trail for the current FPT project. It keeps the original source log information and adds fields that are easier for a reviewer to verify:

- Local relative source file path
- Source document name
- Source entity
- Fiscal year
- Page number, when available
- Statement or table name
- Unit
- Extraction note
- Verification note
- URL, or `not_available` when no URL has been documented

Do not invent URLs or page references. If a source URL is not documented yet, leave it blank or use `not_available`. Every important number used in the model should be traceable to a local source file and a clear extraction note before the valuation is treated as final.

## Practical Reminder

The goal is not just to fill a model. The goal is to build a finance portfolio project that another analyst can trust. Clean sourcing, consistent units, and transparent assumptions are part of the work product.
