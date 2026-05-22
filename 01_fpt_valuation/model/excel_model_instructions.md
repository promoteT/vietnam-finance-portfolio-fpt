# Excel Valuation Model Blueprint

This guide explains how to build the Excel valuation model for the **FPT Valuation & Investment Research** project. The workbook should be clean, transparent, and easy for a finance recruiter or analyst to review.

Do not fabricate FPT financial data. Use only real, sourced financial statements, market data, and clearly documented assumptions. Until real data is collected, use placeholders such as `Input required` instead of invented numbers.

## Modeling Standards

Use a consistent style throughout the workbook:

- Blue font: hardcoded inputs and assumptions
- Black font: formulas
- Green font: links to another sheet
- Yellow fill: key user inputs
- Light gray fill: historical periods
- Light blue fill: forecast periods
- Red text: error checks or warnings

Keep formulas simple and auditable. Avoid hardcoded numbers inside formulas unless they are clearly labeled constants, such as `365` days or `12` months.

## Workbook Structure

Create the workbook with these sheets in this exact order:

1. `Cover`
2. `Raw_Financials`
3. `Assumptions`
4. `Income_Statement`
5. `Balance_Sheet`
6. `Cash_Flow`
7. `DCF`
8. `Comps`
9. `Sensitivity`
10. `Charts`
11. `Output_Summary`

## 1. Cover

### Purpose

The `Cover` sheet introduces the model and helps a reviewer understand what the workbook is, who created it, and how it should be used.

### Required Inputs

- Project title
- Company name
- Ticker
- Exchange
- Author name
- Date created
- Last updated date
- Model version
- Disclaimer that the model is for educational and portfolio purposes only
- Source list summary

### Key Formulas

This sheet should mostly contain labels and links. Useful formulas include:

```text
=TODAY()
=Output_Summary!target_price_cell
=Output_Summary!recommendation_cell
```

Use links to bring the final valuation conclusion from `Output_Summary` into the cover page.

### Checks

- The model date is current.
- The company name and ticker match across all sheets.
- The version number is updated after major changes.
- The disclaimer is visible.

### Common Mistakes To Avoid

- Leaving the cover page blank.
- Writing an investment recommendation before the analysis is complete.
- Forgetting to update the date or version.
- Adding decorative content that makes the workbook look less professional.

## 2. Raw_Financials

### Purpose

The `Raw_Financials` sheet stores historical financial data exactly as collected from official sources. This sheet should act as the source-of-truth for historical income statement, balance sheet, and cash flow data.

### Required Inputs

- Historical fiscal years
- Revenue
- Gross profit
- Operating profit
- Net income
- Total assets
- Total equity
- Total debt
- Cash
- Operating cash flow
- Capital expenditure
- Free cash flow, if reported or calculated separately
- Source notes for each data set

These inputs can come from `01_fpt_valuation/data/financial_statements_template.csv` after the placeholder row is replaced with real sourced data.

### Key Formulas

Keep raw reported data as hardcoded sourced inputs. Add helper calculations only when useful:

```text
Gross Margin = Gross Profit / Revenue
Operating Margin = Operating Profit / Revenue
Net Margin = Net Income / Revenue
Revenue Growth = Current Year Revenue / Prior Year Revenue - 1
Free Cash Flow = Operating Cash Flow - Capital Expenditure
Debt / Equity = Total Debt / Total Equity
```

### Checks

- Historical years are in chronological order.
- Every historical number has a source.
- Free cash flow calculation is consistent across all years.
- Units are consistent, such as VND million, VND billion, or VND trillion.
- Reported figures tie to annual reports or filings.

### Common Mistakes To Avoid

- Mixing units across years.
- Typing numbers without source notes.
- Changing raw reported numbers to make ratios look cleaner.
- Combining fiscal-year and calendar-year data without explanation.
- Treating cash outflow capex as positive in one place and negative in another without consistency.

## 3. Assumptions

### Purpose

The `Assumptions` sheet centralizes all forecast and valuation assumptions so the model is easy to audit and update.

### Required Inputs

- Forecast period
- Revenue growth assumptions
- Gross margin assumptions
- Operating margin assumptions
- Tax rate
- Depreciation and amortization assumptions
- Capital expenditure assumptions
- Working capital assumptions
- Debt assumptions
- Cash assumptions
- WACC inputs
- Terminal growth rate
- Exit multiple, if used
- Diluted shares outstanding
- Current share price

These inputs can be documented using `01_fpt_valuation/data/assumptions_template.csv`.

### Key Formulas

Useful formulas include:

```text
Cost of Equity = Risk-Free Rate + Beta * Equity Risk Premium
After-Tax Cost of Debt = Pre-Tax Cost of Debt * (1 - Tax Rate)
WACC = Equity Weight * Cost of Equity + Debt Weight * After-Tax Cost of Debt
```

### Checks

- Every assumption has a source or explanation.
- Forecast assumptions are linked to operating drivers, not arbitrary percentages.
- WACC components reconcile to the `DCF` sheet.
- Terminal growth is below WACC.
- Shares outstanding and current price are sourced.

### Common Mistakes To Avoid

- Hardcoding assumptions directly inside forecast formulas.
- Using aggressive growth assumptions without explanation.
- Forgetting to update WACC after changing debt or equity assumptions.
- Using a terminal growth rate that is higher than WACC.
- Mixing nominal and real assumptions without explanation.

## 4. Income_Statement

### Purpose

The `Income_Statement` sheet shows historical and forecast profitability. It should explain how revenue becomes operating profit and net income.

### Required Inputs

- Historical income statement line items linked from `Raw_Financials`
- Forecast revenue growth assumptions linked from `Assumptions`
- Gross margin assumptions
- Operating expense assumptions
- Tax rate assumptions
- Interest income and expense assumptions, if modeled

### Key Formulas

```text
Revenue = Prior Year Revenue * (1 + Revenue Growth)
Gross Profit = Revenue * Gross Margin
Operating Expenses = Revenue * Operating Expense %
Operating Profit = Gross Profit - Operating Expenses
Operating Margin = Operating Profit / Revenue
Tax Expense = Profit Before Tax * Effective Tax Rate
Net Income = Profit Before Tax - Tax Expense
Net Margin = Net Income / Revenue
```

### Checks

- Historical revenue ties to `Raw_Financials`.
- Forecast revenue growth links to `Assumptions`.
- Margins are calculated consistently across historical and forecast periods.
- Net income links to `Balance_Sheet` retained earnings and `Cash_Flow`.
- Negative tax or unusual margin movements are explained.

### Common Mistakes To Avoid

- Forecasting revenue without a visible driver.
- Forgetting to link net income to the cash flow statement.
- Applying tax rate to operating profit instead of profit before tax.
- Mixing margin formulas and absolute expense formulas without clarity.
- Leaving unexplained jumps in margin assumptions.

## 5. Balance_Sheet

### Purpose

The `Balance_Sheet` sheet forecasts the company’s financial position. It should show how assets, liabilities, and equity evolve over time.

### Required Inputs

- Historical balance sheet items linked from `Raw_Financials`
- Cash
- Accounts receivable, if available
- Inventory, if relevant
- Other current assets
- Property, plant, and equipment
- Total assets
- Accounts payable, if available
- Debt
- Other liabilities
- Total equity
- Retained earnings

### Key Formulas

```text
Accounts Receivable = Revenue / 365 * Days Sales Outstanding
Inventory = Cost of Goods Sold / 365 * Inventory Days
Accounts Payable = Cost of Goods Sold / 365 * Payable Days
Ending PP&E = Beginning PP&E + Capital Expenditure - Depreciation
Retained Earnings = Prior Year Retained Earnings + Net Income - Dividends
Total Assets = Cash + Current Assets + Non-Current Assets
Total Liabilities And Equity = Total Liabilities + Total Equity
Balance Check = Total Assets - Total Liabilities And Equity
```

### Checks

- Balance sheet balances in every year.
- Cash links to the ending cash balance from `Cash_Flow`.
- Debt links to financing assumptions.
- Retained earnings links to net income and dividends.
- Working capital accounts are consistent with revenue and cost assumptions.

### Common Mistakes To Avoid

- Forcing cash to make the balance sheet balance without understanding the issue.
- Forgetting to link depreciation to PP&E.
- Forecasting balance sheet accounts as flat numbers without a driver.
- Ignoring debt repayment or new borrowing assumptions.
- Leaving balance checks unresolved.

## 6. Cash_Flow

### Purpose

The `Cash_Flow` sheet converts accounting earnings into cash flow. It should support free cash flow calculations used in the DCF.

### Required Inputs

- Net income from `Income_Statement`
- Depreciation and amortization
- Working capital changes from `Balance_Sheet`
- Capital expenditure
- Debt issuance or repayment
- Dividends, if modeled
- Beginning cash balance

### Key Formulas

```text
Operating Cash Flow = Net Income + D&A - Change In Net Working Capital
Free Cash Flow To Firm = EBIT * (1 - Tax Rate) + D&A - Capex - Change In Net Working Capital
Net Change In Cash = Cash From Operations + Cash From Investing + Cash From Financing
Ending Cash = Beginning Cash + Net Change In Cash
Cash Flow Check = Ending Cash - Balance_Sheet Ending Cash
```

### Checks

- Net income links from `Income_Statement`.
- Ending cash ties to `Balance_Sheet`.
- Capital expenditure sign convention is consistent.
- Free cash flow used in `DCF` is clearly defined.
- Working capital changes are calculated from balance sheet movements.

### Common Mistakes To Avoid

- Treating capex as positive in one formula and negative in another.
- Double-counting depreciation.
- Using net income instead of EBIT after tax for free cash flow to firm.
- Forgetting working capital changes.
- Linking DCF free cash flow to the wrong cash flow line.

## 7. DCF

### Purpose

The `DCF` sheet estimates intrinsic value using forecast free cash flows, WACC, and terminal value.

### Required Inputs

- Free cash flow to firm from `Cash_Flow`
- WACC from `Assumptions`
- Terminal growth rate from `Assumptions`
- Exit multiple, if used
- Net debt
- Non-operating assets, if applicable
- Diluted shares outstanding
- Current share price

### Key Formulas

```text
Discount Factor = 1 / (1 + WACC) ^ Year Number
PV Of Free Cash Flow = Free Cash Flow * Discount Factor
Terminal Value = Final Year FCF * (1 + Terminal Growth Rate) / (WACC - Terminal Growth Rate)
PV Of Terminal Value = Terminal Value * Final Year Discount Factor
Enterprise Value = Sum Of PV FCF + PV Of Terminal Value
Equity Value = Enterprise Value - Net Debt + Non-Operating Assets
Implied Share Price = Equity Value / Diluted Shares Outstanding
Upside / Downside = Implied Share Price / Current Share Price - 1
```

### Checks

- WACC is greater than terminal growth rate.
- Terminal value is reviewed as a percentage of enterprise value.
- Free cash flow links correctly from `Cash_Flow`.
- Net debt equals total debt minus cash.
- Implied share price links to `Output_Summary`.

### Common Mistakes To Avoid

- Using free cash flow to equity in an enterprise value DCF.
- Forgetting to subtract net debt.
- Using an unsupported terminal growth rate.
- Letting terminal value dominate the valuation without commentary.
- Hardcoding WACC or terminal value directly in the DCF sheet.

## 8. Comps

### Purpose

The `Comps` sheet compares FPT with relevant listed peers. It helps assess valuation multiples, growth, profitability, and market positioning.

### Required Inputs

- Peer company names
- Tickers
- Exchange or country
- Market capitalization
- Enterprise value
- Revenue
- EBITDA or operating profit
- Net income
- Revenue growth
- Operating margin
- P/E
- EV/Revenue
- EV/EBITDA or EV/EBIT
- Source notes

### Key Formulas

```text
Enterprise Value = Market Capitalization + Total Debt - Cash
P/E = Market Capitalization / Net Income
EV/Revenue = Enterprise Value / Revenue
EV/EBITDA = Enterprise Value / EBITDA
EV/EBIT = Enterprise Value / Operating Profit
Median Multiple = MEDIAN(peer multiple range)
Implied Equity Value = Implied Enterprise Value - Net Debt
Implied Share Price = Implied Equity Value / Diluted Shares Outstanding
```

### Checks

- Peer companies are relevant and explained.
- Market data dates are consistent.
- Multiples are calculated using the same fiscal period.
- Negative or unusual multiples are flagged.
- Median and average multiples exclude inappropriate outliers when justified.

### Common Mistakes To Avoid

- Comparing companies with very different business models without explanation.
- Mixing trailing and forward multiples.
- Using stale market capitalization data.
- Ignoring currency differences.
- Keeping negative multiples in averages without review.

## 9. Sensitivity

### Purpose

The `Sensitivity` sheet shows how valuation changes when key assumptions change. It demonstrates that the investment conclusion depends on assumptions, not a single point estimate.

### Required Inputs

- Base case implied share price from `DCF`
- WACC range
- Terminal growth range
- Revenue growth range
- Operating margin range
- Exit multiple range, if used

### Key Formulas

Use Excel data tables or linked formulas for sensitivity outputs:

```text
Value Per Share = DCF Implied Share Price Under Selected Assumptions
Upside / Downside = Sensitized Share Price / Current Share Price - 1
```

Recommended tables:

- WACC vs. terminal growth
- Revenue growth vs. operating margin
- Exit multiple vs. WACC

### Checks

- Base case in the sensitivity table matches the `DCF` base case.
- Sensitivity ranges are reasonable and symmetrical where possible.
- Output cells link to the valuation model.
- Formatting makes upside and downside easy to read.

### Common Mistakes To Avoid

- Hardcoding sensitivity outputs.
- Making ranges too narrow to be useful.
- Making ranges so wide they become unrealistic.
- Forgetting to label the base case.
- Breaking data tables by moving linked input cells.

## 10. Charts

### Purpose

The `Charts` sheet presents the model visually. It should help a reviewer quickly understand growth, profitability, cash flow, valuation, and sensitivity.

### Required Inputs

- Revenue history and forecast
- Operating profit and margin
- Net income and net margin
- Free cash flow
- DCF valuation bridge
- Sensitivity outputs
- Comparable company multiples

### Key Formulas

Charts should link to clean chart ranges. Helpful supporting formulas include:

```text
Chart Revenue = Income_Statement revenue line
Chart Operating Margin = Income_Statement operating margin line
Chart FCF = Cash_Flow free cash flow line
Chart Valuation Output = DCF valuation bridge lines
```

### Checks

- Charts update automatically when assumptions change.
- Historical and forecast periods are visually distinct.
- Chart titles are clear.
- Units are labeled.
- Axes are readable.

### Common Mistakes To Avoid

- Creating charts from messy ranges.
- Forgetting to label units.
- Using too many colors.
- Making charts that do not support the investment thesis.
- Showing forecast data without distinguishing it from historical data.

## 11. Output_Summary

### Purpose

The `Output_Summary` sheet is the final dashboard-style summary for the model. It should communicate the valuation conclusion clearly and professionally.

### Required Inputs

- Current share price
- DCF implied share price
- Comps implied share price
- Valuation range
- Upside or downside
- Recommendation placeholder
- Key assumptions
- Key risks
- Main valuation charts

### Key Formulas

```text
Valuation Range Low = MIN(selected valuation outputs)
Valuation Range High = MAX(selected valuation outputs)
Base Case Target Price = DCF base case or weighted valuation output
Upside / Downside = Base Case Target Price / Current Share Price - 1
```

If using a blended valuation:

```text
Blended Value = DCF Value * DCF Weight + Comps Value * Comps Weight
```

### Checks

- Summary outputs tie to `DCF`, `Comps`, and `Sensitivity`.
- Recommendation is supported by valuation and risk analysis.
- Key assumptions match the `Assumptions` sheet.
- The final output is understandable without reviewing every sheet.
- No placeholder text remains in the final version.

### Common Mistakes To Avoid

- Manually typing final valuation outputs.
- Presenting a recommendation without explaining assumptions.
- Ignoring risks in the summary.
- Showing too many metrics without a clear takeaway.
- Leaving broken links or placeholder cells.

## Final Quality Checklist

Before sharing the model, confirm:

- All real data is sourced.
- No fabricated FPT numbers are included.
- Historical financials tie to source documents.
- The balance sheet balances.
- Ending cash links between `Cash_Flow` and `Balance_Sheet`.
- DCF free cash flow links correctly.
- WACC and terminal growth assumptions are documented.
- Sensitivity tables update correctly.
- Output summary links to model outputs.
- The workbook is readable, professional, and easy to audit.
