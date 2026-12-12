# Sales Performance

A Power BI report on two years of retail orders, 26 October 2022 to 25 October 2024, for an operation selling in five Romanian cities: Brăila, Craiova, Galați, Ploiești and Târgu Mureș. The report answers where the revenue comes from, when it comes, and where the returns are eating into it. Published to the web, so it opens for anyone without a Power BI account.

**Live report:** https://app.powerbi.com/view?r=eyJrIjoiNDg2YjgwOTItMDZlOC00YTI4LTlmMzctNzM1NjM3MWE3ZDQ3IiwidCI6ImVhZjYyNGM4LWEwYzQtNDE5NS04N2QyLTQ0M2U1ZDc1MTZjZCIsImMiOjh9

## What is on the report

Three pages, with a slicer rail down the left of each: time of day, region, a date range and product category, plus sales rep on the first two pages.

**Page 1, sales overview.** Seven cards along the top: total quantity 11K, total sales $3.81M, total profit $0.8M, average order size $351.63, month-on-month growth 3.3%, year-on-year growth -1.1%, and a 19% return rate. Below them: sales trend by year, sales by time of day, sales by day of week, and a matrix of every hour of the week with the sales in each cell.

**Page 2, breakdowns.** Sales split by product category, profit margin by year, quarter and month, sales by sales rep, sales and returns side by side by region, sales by product, and sales by region again.

**Page 3, insights.** Three written observations and two recommendations, the short read of pages 1 and 2.

## What the numbers show

**Electronics carries the business.** $2.29M of the $3.81M, 60.06% of all sales, against $765K for kitchen appliances (20.1%) and $755K for sports (19.84%). One category out of three, six out of every ten dollars.

**Sales peak in the morning, by a distance.** Morning brings $1.90M, then the afternoon at $813K, the evening at $602K and the night at $486K. The morning is more than twice the afternoon.

**The week is flat, which makes the small differences matter.** Thursday is the strongest day at $593K, then Wednesday $583K, Saturday $572K, Friday $561K, Tuesday $545K, Sunday $498K and Monday $453K. The spread between the best and worst day is 31%.

**Every city sells about the same, and returns are the difference.** Sales: Brăila $790K, Târgu Mureș $776K, Craiova $754K, Galați $752K, Ploiești $733K. Returns: Brăila $125K, Târgu Mureș $146K, Craiova $153K, Galați $156K, Ploiești $143K. Galați has the worst return rate of the five at 20.8%, against 15.9% in Brăila.

**The five reps are close.** Cristian Popescu $847K, Iulia Ionescu $778K, Alina Georgescu $741K, Dragoș Petrescu $727K, Cosmin Petrescu $713K. A 19% gap between first and last.

**The trend peaks in 2023.** Sales climb from the partial 2022 stretch to a high point in 2023, then ease back through 2024, and the report shows a forecast band continuing that line. Profit margin sits around 21.8% in 2022, the year with the least volume.

## Data notes

- The figures in this report are sample data, not a client's real results. The orders, totals and names are there to show what the dashboard does.
- The date range starts on 26 October 2022, so 2022 is a two-month stub against twelve months in 2023 and ten in 2024. Any year-on-year comparison on this report compares a stub to a full year, and the same is true of the year-on-year growth card.
- The first KPI card is titled "Total Profite"; the measure behind it is profit.
- The hourly matrix stores its cells as conditional formatting, so the numbers are visible but the cell formatting carries most of the meaning.
- Two product names appear on the product chart, televisions at $812K and air fryer at $765K, and the visual scrolls for the rest.

## Forecasting

The dashboard answers what happened. `forecasting/` answers the next question on the same order data, in Python: what will the next quarter's revenue be, and how wrong could that be?

Seven models were compared on a rolling-origin backtest, nine monthly origins with a three-month horizon. The winner is simple exponential smoothing, and it wins because the series is a stable level rather than a trend or a season: the fitted smoothing weight is zero, so the forecast is the average with an honest interval around it.

- Next quarter (Oct-Dec 2024): **$474,609**, 80% range $432,496 to $519,107.
- Out of sample: **10.8% MAPE** across 27 backtested months, 9.0% on a six-month holdout.

`forecasting/README.md` has the full write-up, `forecasting/forecast_sales.ipynb` is the executed analysis, and the data it runs on is in `forecasting/data/`.
