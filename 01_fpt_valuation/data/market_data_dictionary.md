# FPT Market Data Dictionary

This data dictionary explains the columns in `price_data_fpt.csv`.

The dataset was exported from the workbook `FPT_HOSE_202101_202512_tong_hop.xlsx`, using the sheet `TongHop`. It contains **1,153 trading-day rows** covering the date range **2021-01-04 to 2025-11-28**.

## Column Definitions

| Column | Definition | Unit | Source file | Source sheet | How it is used in Python analysis | Caveats |
|---|---|---|---|---|---|---|
| `date` | Trading date for the FPT share price observation. | Date in `YYYY-MM-DD` format | `FPT_HOSE_202101_202512_tong_hop.xlsx` | `TongHop` | Used to sort observations chronologically and calculate time-series metrics. | Dates were converted from the workbook date column `Ngày`. Duplicate dates were removed by keeping the first occurrence. |
| `close_price` | Closing share price for FPT on the trading date. | Thousand VND | `FPT_HOSE_202101_202512_tong_hop.xlsx` | `TongHop` | Used to calculate daily returns, cumulative returns, rolling volatility, drawdown, and maximum drawdown. | Based on the workbook column `Giá đóng cửa (nghìn VNĐ)`, so it is in thousand VND unless later converted. |
| `volume` | Matched-order trading volume for FPT on the trading date. | Shares | `FPT_HOSE_202101_202512_tong_hop.xlsx` | `TongHop` | Used to analyze trading activity and can support liquidity review. | Based on the workbook column `GD khớp lệnh - Khối lượng`. It does not include separate negotiated transaction volume unless added later. |

## General Caveats

- The output contains 1,153 trading-day rows.
- The exported date range is 2021-01-04 to 2025-11-28.
- `close_price` is in thousand VND because the source workbook column is `Giá đóng cửa (nghìn VNĐ)`.
- Duplicate dates were removed by keeping the first occurrence.
- Extra workbook columns were ignored during export.
- Do not fabricate missing prices or volumes. Any future changes should be documented in `source_log_fpt.csv`.
