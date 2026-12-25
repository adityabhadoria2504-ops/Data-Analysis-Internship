# Week 3 – HR Data Visualization & Reporting

## Project overview
This week converts the simulated HR dataset used in Weeks 1 and 2 into an interactive dashboard and stakeholder-focused report.

## Open the dashboard
Open [HR_Analytics_Dashboard.html](./HR_Analytics_Dashboard.html) in a modern browser. The dashboard loads `hr_employee_data_cleaned.csv` from this repository and uses Plotly.js and Papa Parse from public CDNs, so an internet connection is required. Use the Department filter to update KPI cards and charts.

## Main deliverables
- `HR_Analytics_Dashboard.html` – interactive dashboard with workforce, salary, performance, training, absence and location views.
- `Week_3_Visualization_Reporting_Report.docx` – report explaining design choices, metrics, visual interpretation, confounders, recommendations and limitations.
- `Week_3_HR_Dashboard_Data.xlsx` – supporting analyzed data and statistical summaries.

## Key dataset indicators
- 200 simulated employee records.
- Average performance rating: 3.19 / 5.
- Average annual salary: INR 726,500.
- Average training hours: 29.6.
- Average absence days: 8.6.

## Statistical context
Week 2 identified a small negative bivariate Spearman association between training hours and performance ratings (rho = -0.183, p = 0.0094). An exploratory adjusted model also included age, salary, tenure, absence, department and location. These are associations in synthetic data, not causal conclusions. The report discusses measured and unmeasured confounders.

## Limitations and responsible use
The dataset is fictional and intended for learning only. It does not describe a real employer. Do not use these results for individual employment decisions. Department salary averages are not like-for-like pay comparisons, and absence patterns must be interpreted with context.
