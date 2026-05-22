# Excel Model Instructions

This document explains how to build the Excel model for the **FPT Valuation & Investment Research** project. The model should be transparent, easy to audit, and based only on real financial data from credible public sources.

Do not fabricate financial data. Use placeholders until official historical financial statements, market data, and assumptions are collected.

## Model Structure

Recommended workbook tabs:

- `Cover`
- `Sources`
- `Historical Financials`
- `Assumptions`
- `Income Statement`
- `Balance Sheet`
- `Cash Flow Statement`
- `DCF Valuation`
- `WACC`
- `Comparable Companies`
- `Sensitivity Analysis`
- `Charts`

## Income Statement Forecast

Build the income statement forecast from historical revenue, cost, expense, and profit data.

Suggested steps:

1. Input historical revenue by segment if available.
2. Calculate historical revenue growth.
3. Forecast revenue using explicit growth assumptions.
4. Forecast gross profit using gross margin assumptions.
5. Forecast selling, general, and administrative expenses as a percentage of revenue.
6. Forecast operating profit and operating margin.
7. Forecast interest income, interest expense, and other income if material.
8. Forecast tax expense using an effective tax rate.
9. Calculate net income and net margin.

Key checks:

- Revenue growth assumptions should be explainable.
- Margins should be consistent with historical performance and business drivers.
- Forecasts should not rely on unsupported assumptions.

## Balance Sheet Forecast

Build the balance sheet forecast using operating drivers and historical ratios.

Suggested steps:

1. Forecast working capital accounts such as accounts receivable, inventory, and accounts payable.
2. Use days sales outstanding, inventory days, and payable days where appropriate.
3. Forecast property, plant, and equipment using capital expenditure and depreciation assumptions.
4. Forecast debt balances using repayment and new borrowing assumptions.
5. Forecast cash as the balancing item or link it to the cash flow statement.
6. Forecast retained earnings using prior retained earnings plus net income minus dividends.

Key checks:

- Total assets must equal total liabilities plus equity.
- Working capital assumptions should align with the business model.
- Debt and cash balances should be linked consistently across statements.

## Cash Flow Forecast

Build the cash flow statement using the indirect method.

Suggested steps:

1. Start with net income.
2. Add back non-cash expenses such as depreciation and amortization.
3. Adjust for changes in working capital.
4. Subtract capital expenditures.
5. Include debt issuance, debt repayment, dividends, and other financing items.
6. Calculate net change in cash.
7. Link ending cash to the balance sheet.

Key checks:

- Ending cash should match the balance sheet.
- Free cash flow should be clearly defined.
- Capital expenditures should be linked to growth and asset requirements.

## DCF Valuation

Use a discounted cash flow model to estimate intrinsic equity value.

Suggested steps:

1. Calculate free cash flow to the firm.
2. Forecast explicit free cash flows for a reasonable forecast period.
3. Estimate WACC.
4. Estimate terminal value.
5. Discount forecast free cash flows and terminal value to present value.
6. Add non-operating assets if applicable.
7. Subtract net debt and other claims.
8. Divide equity value by diluted shares outstanding to estimate value per share.

Key checks:

- Free cash flow should reconcile with the three-statement model.
- Valuation assumptions should be visible and easy to change.
- The model should separate operating value from non-operating adjustments.

## WACC

Estimate the weighted average cost of capital using market-based assumptions where possible.

Suggested components:

- Risk-free rate
- Equity risk premium
- Beta
- Cost of equity
- Pre-tax cost of debt
- Tax rate
- After-tax cost of debt
- Market value of equity
- Market value of debt
- Target capital structure

Formula:

```text
WACC = (E / (D + E)) * Cost of Equity + (D / (D + E)) * Cost of Debt * (1 - Tax Rate)
```

Document the source for every WACC input.

## Terminal Value

Estimate terminal value using one or both of the following methods:

- Gordon growth method
- Exit multiple method

Gordon growth formula:

```text
Terminal Value = Final Year Free Cash Flow * (1 + Terminal Growth Rate) / (WACC - Terminal Growth Rate)
```

Key checks:

- Terminal growth should not exceed a reasonable long-term economic growth assumption.
- Terminal value should be reviewed as a percentage of total enterprise value.
- Exit multiple assumptions should be supported by comparable company analysis.

## Sensitivity Analysis

Build sensitivity tables to test how valuation changes under different assumptions.

Recommended sensitivities:

- WACC vs. terminal growth rate
- Revenue growth vs. operating margin
- Exit multiple vs. WACC
- Terminal growth vs. long-term margin

Key checks:

- Sensitivity tables should link directly to the valuation model.
- Outputs should show value per share, enterprise value, or equity value.
- Clearly highlight the base case.

## Modeling Best Practices

- Use consistent color coding for inputs, formulas, and links.
- Keep assumptions on a dedicated tab.
- Avoid hardcoded numbers inside formulas.
- Add source notes for all historical data.
- Use error checks for balance sheet balance, cash flow linkage, and valuation outputs.
- Keep the model simple enough for another analyst to audit.
