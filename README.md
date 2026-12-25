# Data Analytics Portfolio

Analytics work in one place: three case studies that run through the same six stages, a streaming analysis with the dashboards and the data behind it, two published Power BI reports, and two BI projects built end to end in BigQuery and Tableau. Most folders open with a README that says what the project asked and what it found.

## Projects

### Automatidata
New York City Taxi and Limousine Commission data. A full PACE-framed project: proposal, understanding the data, exploratory analysis, hypothesis testing, regression analysis, and machine learning, with an executive summary at each stage.

### TikTok
Classifying claims in TikTok videos, separating claims from opinions. Proposal, understanding the data, EDA, hypothesis testing, regression, and a classification model, framed as a data team working alongside a product team.

### Waze
User churn analysis on Waze app data. Understanding the data, EDA, hypothesis testing, and a regression model looking at what drives churn.

### Cyclistic Bike-Share
A Tableau dashboard and a BigQuery pipeline answering one question for a bike-share operator: where should Cyclistic put its next stations in New York City? Rides are joined to zip boundaries and daily weather, aggregated into a table the dashboard can draw fast, and split by rider type throughout. Three dashboards: seasonality, neighborhood maps, and trip minutes by start and end location.

### Google Fiber Repeat Calls
A Tableau dashboard on why customers call support back, built from three market-level call tables unioned in BigQuery. The findings: repeat calls are front-loaded into the first two days, one market carries the repeat problem while another carries the volume, and internet and wifi issues drive the next-day repeats.

### Spotify
Spotify streaming data across songs, artists and monthly listeners, built into two dashboards: a Power BI report and an Excel pivot workbook. It looks at which songs and artists hold the most streams over time, whether a high chart peak or a long stay on the chart matters more, and how much of an artist's total comes from being featured on someone else's record.

### Data Careers Survey
A Power BI report on the Data Professional Survey, 630 respondents. It covers what the data roles pay, which languages people actually use, and how they rate their pay against their work-life balance. Published to the web so it opens without a Power BI account.

### Sales Performance
A Power BI report on two years of retail orders across five Romanian cities, built around three questions: which category carries the revenue, when in the week the sales land, and where returns are eating into them. Three pages, published to the web. The `forecasting/` folder takes the same order data into Python and forecasts the next quarter's revenue, with a rolling-origin backtest of seven models and prediction intervals.

### AI-Assisted Weekly Reporting
A pipeline that drafts the weekly sales report and leaves the sign-off to a person. pandas cleans the raw sales export and validates it, a Gemini call writes the week-over-week commentary by region and sorts the free-text issue notes into categories, and the result lands in a table Power BI reads with an empty `reviewed` column for the human check. The accuracy number comes from hand-checking 50 records against the model's categories.

## Structure

The folders do not all hold the same thing, because the projects do not all produce the same thing.

**The case studies** (Automatidata, TikTok, Waze) run through six stages, each with a notebook and a short executive summary:

```
project/
  project_proposal/      scope, milestones, PACE strategy
  Understand The Data/   first pass, data dictionary, structure checks
  EDA/                   exploratory analysis notebook + executive summary
  hypothesis_testing/    statistical tests and what they concluded
  regression_analysis/   regression modelling
  machine_learning/      model building and evaluation
```

**Cyclistic-Bike-Share** holds its README, the BigQuery query in `sql/`, a 1,669-row sample of the dataset that query produces in `data/`, the Tableau workbook and a note on its tabs, worksheets and calculated fields in `tableau/`, and the deck, the executive summary and the planning documents in `docs/`.

**Google-Fiber-Repeat-Calls** holds its README, the union query in `sql/`, the full 1,350-row dataset in `data/`, the Tableau workbook itself in `tableau/`, and the deck, the executive summary and the planning documents in `docs/`.

**Spotify** holds the working files: the Power BI report, the Excel workbook, the presentation, and the three CSVs the analysis was built on.

**Data Careers Survey** and **Sales Performance** are published dashboards. The folder holds the README with the findings and the link to the live report, which opens in a browser without Power BI installed. Sales Performance also carries a `forecasting/` subfolder: the notebook, its data and its write-up.

## Links

- Portfolio page: https://rune-fir-98a.notion.site/Yousef-El-Menyawi-17d76599224d805cb708f73c5a9a5390
- LinkedIn: https://www.linkedin.com/in/yousef-menyawi-42a830220
- Email: ymenyawi@gmail.com

