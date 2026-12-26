# Week 3 – HR Data Visualization & Reporting

## Objective
Translate the statistical findings from Weeks 1 and 2 into accessible visualizations and a dashboard for HR stakeholders.

## Open the dashboard
Open [HR_Analytics_Dashboard.html](./HR_Analytics_Dashboard.html) in a modern browser. The dashboard loads the cleaned dataset from [Week 1](../Week_1/hr_employee_data_cleaned.csv) using a public raw GitHub URL and uses Plotly.js and Papa Parse from public CDNs. An active internet connection is required. Use the Department filter to update the KPI cards and charts.

## Main deliverables
- `HR_Analytics_Dashboard.html` – interactive dashboard with workforce, salary, performance, training, absence and location views.
- `Week_3_Visualization_Reporting_Report.docx` – report explaining the visual design, metrics, interpretation, confounders, recommendations and limitations.
- `Week_3_HR_Dashboard_Data.xlsx` – supporting dashboard data and statistical summaries.

## Dashboard views
- Employee headcount by department.
- Average annual salary by department.
- Performance-rating distribution.
- Training hours versus performance rating.
- Absence days by department.
- Employee headcount by location.

## Key dataset indicators
- 200 simulated employee records.
- Average performance rating: 3.19 / 5.
- Average annual salary: INR 726,500.
- Average training hours: 29.6.
- Average absence days: 8.6.

## Statistical context
Week 2 identified a small negative bivariate Spearman association between training hours and performance ratings (rho = -0.183, p = 0.0094). This is an association in synthetic data, not a causal conclusion. The report discusses measured and unmeasured confounders.

## Limitations and responsible use
The dataset is fictional and intended for learning only. It does not describe a real employer. Do not use these results for individual employment decisions. Department salary averages are not like-for-like pay comparisons, and absence patterns require contextual interpretation.
