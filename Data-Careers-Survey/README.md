# Data Careers Survey

A Power BI report on the Data Professional Survey, 630 people working in data or trying to get into it. It answers three questions: what the roles pay, what people actually use, and how they feel about the work. The report is published to the web, so it opens for anyone without a Power BI account.

**Live report:** https://app.powerbi.com/view?r=eyJrIjoiNjJhNDNkNDItM2IzYS00YWUyLTk1YjktMGUxNjkyZDIwNGZlIiwidCI6ImVhZjYyNGM4LWEwYzQtNDE5NS04N2QyLTQ0M2U1ZDc1MTZjZCIsImMiOjh9

## What is on the page

One page, ten visuals and three slicers:

- Two cards at the top: 630 respondents and 53K average yearly salary.
- Average yearly salary by role title, a bar chart across the seven role groups.
- Favorite programming language, a column chart of Python, R, other and SQL.
- Count by average yearly salary, a scatter of the salary bands against how many people sit in each.
- Salary by country, a treemap of the United States, Other, India, Canada and the United Kingdom.
- Count by gender, a donut of 74.29% male and 25.71% female.
- Two gauges: happiness with salary at 4.27 out of 10, work-life balance at 5.74.
- Difficulty breaking into data, a funnel of the five possible answers.
- Three slicers on the right: role title checkboxes, a salary range from 20,000 to 187,500, and a language picker.

## What the numbers show

**Pay follows the title, and the spread is wide.** The survey average is 53K. Data Scientists average 88.3K, then Data Architects at 63.7K, Data Engineers at 60.8K, other roles at 60.5K, Data Analysts at 55.3K and Database Developers at 33.2K. The students and those still looking average 26.6K. The top group earns more than three times the bottom one.

**Python is the default, not a preference.** 420 of the 630 named it, against 101 for R, 49 for other languages and 47 for SQL. Two thirds of the whole survey, on one answer.

**People are more content with the hours than with the money.** Happiness with salary sits at 4.27 out of 10, work-life balance at 5.74. That gap is the clearest signal in the report.

**Most found breaking in neither easy nor difficult.** 42.7% picked the middle answer, 24.8% said difficult, 21.3% easy, 7.0% very difficult and 4.3% very easy. Grouped, 32% found it hard against 26% who found it easy.

**The survey sits heavily in the bottom salary band.** 275 of the 630 are in the lowest band, then 149, 93, 52, 29, 17 and 13 in the top band.

**The slicers change the picture.** Selecting Data Scientist on its own narrows the report to 25 people, and the cards move to 88K average salary, 5.68 for pay satisfaction and 6.12 for work-life balance, all above the survey averages. The best paid group is also the happiest on both counts.

**Who answered.** 74.29% male and 25.71% female. The United States is the largest country group by a wide margin, followed by Other, India, Canada and the United Kingdom.

## Data notes

- Salary is recorded in bands and the report plots each respondent at the middle of their band, which is why there are only seven distinct salary values on the scatter. Every average in the report is an estimate built on those midpoints.
- The axis labels carry a K while the values behind them are dollars. The role chart reads 88,312.5 against ticks marked 0K, 50K and 100K. Read the figures as dollars, the suffix is the part that is wrong.
- The country visual is titled salary by country but it sums average salaries, so it shows total salary weight rather than pay levels. The United Kingdom tile is in the data without a label on the map.
- The funnel's internal cumulative percentages do not reconcile with its own steps, 57.99% at the Difficult step where the two steps above it already add to 67.46%. The percentages printed on the bars are correct and sum to 100%; the hidden cumulative figures are not.
