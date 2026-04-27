# COVID Data Dashboard — India

Analysing COVID-19 trends in India across three waves — tracking daily cases, deaths and recoveries from January 2020 to December 2022.

## Overview

COVID-19 generated more data than any health event in history. This project analyses India's pandemic trajectory — identifying wave peaks, recovery patterns and the human cost of each surge — making complex epidemiological data clear and accessible.

## Key Statistics

| Metric | Value |
|--------|-------|
| Total cases | 67,174,849 |
| Total deaths | 890,295 |
| Total recovered | 64,008,768 |
| Peak daily cases | 404,650 |
| Peak date | 25 April 2021 — Second wave |
| Days analysed | 1,067 |

## The Three Waves

Wave 1 — Mid 2020 — India's first major surge
Wave 2 — April 2021 — The deadliest wave — peak of 404,650 daily cases
Wave 3 — Early 2022 — Omicron variant — high cases, lower fatality

## Charts

### Daily Cases Trend
![Daily Cases](daily_cases.png)

### Daily Deaths Trend
![Daily Deaths](daily_deaths.png)

### Active Cases vs Recovered
![Active vs Recovered](active_vs_recovered.png)

### Monthly Cases
![Monthly Cases](monthly_cases.png)

## How to Run

1. Clone the repository
   git clone https://github.com/Paddu2006/covid-data-dashboard.git

2. Go into the folder
   cd covid-data-dashboard

3. Install dependencies
   pip install pandas numpy matplotlib

4. Run the analysis
   python covid.py

## Tech Stack
Python, Pandas, NumPy, Matplotlib

## What I Learned
- How to simulate realistic epidemic wave patterns
- How cumulative vs daily metrics tell different stories
- How time series visualisation reveals pandemic progression
- How data helped track and communicate a global health crisis

## License
MIT License
