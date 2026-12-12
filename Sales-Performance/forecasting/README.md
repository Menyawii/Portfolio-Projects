# Forecasting revenue: a historical worked example (Oct-Dec 2024)

![Monthly revenue with the Oct-Dec 2024 forecast and its intervals](forecast_chart.svg)

This is a portfolio exercise on the sample retail dataset behind the dashboard in the folder above, not a live forecast. The dashboard reports two years of retail orders and the raw data ends on 25 October 2024. This folder takes the data up to the end of September 2024, fits a forecast on it, and predicts October to December 2024 - the quarter that follows the training window - so that the method can be read, re-run and checked as a worked example.

## What is fitted, and what is predicted

- **Training window:** the 23 complete calendar months, November 2022 to September 2024. Mean monthly revenue across that window is $158,203.
- **Left out of the fit:** the partial October 2024 records (1-25 October). They are in `data/daily_sales.csv`, but not in the monthly series the model is fitted on, because a part-month would drag the estimated level down.
- **Forecast window:** October, November and December 2024. In historical terms this is the quarter immediately after the last complete training month; it is not a forecast of any current or future period.

## The answer

| Month | Forecast | 80% range | 95% range |
|---|---|---|---|
| Oct 2024 | $158,203 | $132,593 - $183,691 | $120,946 - $203,852 |
| Nov 2024 | $158,203 | $132,593 - $183,691 | $120,946 - $203,852 |
| Dec 2024 | $158,203 | $132,593 - $183,691 | $120,946 - $203,852 |
| **Quarter total** | **$474,609** | **$432,496 - $519,107** | **$412,063 - $543,573** |

A flat line is the honest answer here, and the notebook shows why: this series is a stable level with noise around it. It has no trend the tests can detect (ADF p < 0.001, KPSS p >= 0.10 on the monthly series). Two years of data is one and a half annual cycles, so **no seasonal effect was established with this much data** - which is a statement about the evidence available here, not a claim that retail seasonality does not exist.

## How accurate it is

Seven models were fitted and compared on a rolling-origin backtest: 9 monthly origins, each forecasting the next 3 months, 27 out-of-sample months per model.

| Model | MAPE | MAE |
|---|---|---|
| Mean of all history | 10.8% | $15,932 |
| Simple exponential smoothing | 10.8% | $15,932 |
| Holt damped trend | 11.5% | $17,547 |
| SARIMA(1,1,1) | 12.0% | $18,166 |
| Seasonal naive (same month last year) | 12.2% | $17,875 |
| Naive (last month) | 16.4% | $24,904 |
| Drift | 17.6% | $26,828 |

A single six-month holdout (Apr-Sep 2024, fitted on the 17 months before it) agrees: 9.0% MAPE for the chosen model, and the forecast six-month total came within 1.8% of actual.

The two top rows are the same model twice. Simple exponential smoothing estimates its smoothing weight at zero on this data, so its forecast collapses to the sample mean. That is the finding, not a bug: recent months carry no extra information about the next one, and the models that tried to extract trend or seasonality did worse.

## What the data says

- **Revenue is level, not trending.** 23 complete months, mean $158,203, standard deviation $19,555 (12% of the mean), no unit root.
- **The week has a shape; the year is not established.** Monday is the weakest trading day at 84% of the average and Thursday the strongest at 109%. At the monthly grain that averages out, and with two years of data no reliable annual seasonal effect could be shown.
- **December looks strong and cannot be proven so.** December averaged $193,771 across the two Decembers in the data against a $158,203 overall mean, but n = 2 is not evidence, and the seasonal model that used it backtested worse than the flat one.
- **Daily data is the wrong grain.** 36 of 731 days had no orders and single days ranged from $62 to $26,498, so the model works on weekly totals and reports monthly and quarterly figures.

## Files

- `forecast_sales.ipynb` - the analysis, executed, with every number in this README coming out of it.
- `data/daily_sales.csv` - daily revenue and profit per order date, 695 trading days, extracted from the report's model. Runs to 25 October 2024; the part-month is not used in the fit.
- `data/monthly_sales.csv` - the 23 complete calendar months the model is fitted on, November 2022 to September 2024.
- `forecast_chart.svg` - actual monthly revenue with the forecast and its intervals.

## Limitations

- **The forecast is historical.** It covers October to December 2024, the quarter after the training window, and was never a live prediction of a future quarter.
- 23 complete months is one and a half annual cycles. An annual seasonal model needs two, so "December is stronger" is an observation from two Decembers, not a modelled effect, and the seasonal models backtested worse than the level ones.
- The forecast is on gross sales. Returns run at 19% of orders, and a change in the return rate moves net revenue without moving this forecast.
- Promotions, price and marketing spend are not in the dataset, so their effect sits inside the noise rather than in the model.
- The data is the sample retail dataset the dashboard was built on, not live trading.

If two consecutive months come in outside the 80% band, the level has moved: refit the model on the new data rather than waiting for it to catch up.
