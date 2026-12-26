# HR Data Analyst Internship – Weeks 1–3

A practical HR analytics portfolio project using a **simulated dataset of 200 fictional employees**. The repository documents the workflow from data collection and cleaning through statistical analysis, visualisation and stakeholder reporting.

> **Dataset note:** All employee records are synthetic. They do not represent a real company or real people. This project is for learning and demonstration only.

## Project roadmap

| Week | Focus | Key outputs |
|---|---|---|
| [Week 1](#week-1--data-collection--preparation) | Data collection and preparation | Cleaned dataset, cleaning workbook, Python cleaning script and report |
| [Week 2](#week-2--statistical-analysis) | Statistical analysis | Analysis workbook, Python analysis script and statistical report |
| [Week 3](#week-3--data-visualisation--reporting) | Data visualisation and reporting | Interactive HR dashboard, dashboard workbook and reporting document |
| [Week 4](#week-4--hr-metrics--predictive-analytics) | HR metrics and predictive analytics | Attrition classification, model evaluation, reproducible Python script and report |

---

## Week 1 – Data Collection & Preparation

Prepared the simulated HR dataset by identifying and resolving data-quality issues, standardising fields and validating the cleaned output.

### Deliverables
- [`hr_employee_data_raw.csv`](./hr_employee_data_raw.csv) – raw simulated employee data with intentional quality issues.
- [`hr_employee_data_cleaned.csv`](./hr_employee_data_cleaned.csv) – cleaned dataset used in the later analysis.
- [`HR_Data_Cleaning_Workbook.xlsx`](./HR_Data_Cleaning_Workbook.xlsx) – raw and cleaned data, cleaning log and validation summary.
- [`Week_1_HR_Data_Cleaning_Report.docx`](./Week_1_HR_Data_Cleaning_Report.docx) – documentation of the cleaning work.
- [`clean_hr_data Python script`](./clean_hr_data%20Python%20script) – reproducible Python cleaning script.

### Cleaning workflow
1. Remove exact duplicate rows.
2. Standardise categorical text.
3. Parse hire dates.
4. Validate numeric ranges.
5. Impute missing numeric values using medians.
6. Label missing categories and invalid email values as `Unknown`.
7. Validate row counts, unique IDs and summary statistics.

### Validation results
- Raw rows: **205**
- Exact duplicate rows removed: **5**
- Cleaned rows: **200**
- Unique employee IDs: **200**
- Null values after cleaning: **0**

## Week 2 – Statistical Analysis

Used the cleaned HR dataset to explore workforce patterns and relationships between employee attributes, training, performance and absence. Results are exploratory associations and should not be interpreted as evidence of causation.

### Deliverables
- [`Week_2_HR_Statistical_Analysis.xlsx`](./Week_2_HR_Statistical_Analysis.xlsx) – statistical analysis workbook.
- [`week2_analysis_script.py`](./week2_analysis_script.py) – Python analysis script.
- [`Week_2_Statistical_Analysis_Report.docx`](./Week_2_Statistical_Analysis_Report.docx) – statistical findings and interpretation.

## Week 3 – Data Visualisation & Reporting

Translated the analysis into an interactive dashboard and a written report for reviewing workforce, compensation, performance, learning and attendance patterns.

### Deliverables
- [**Open the interactive HR Analytics Dashboard**](./HR_Analytics_Dashboard.html) – department filter, KPI cards and six visualisations.
- [`Week_3_HR_Dashboard_Data.xlsx`](./Week_3_HR_Dashboard_Data.xlsx) – supporting dashboard data and summaries.
- [`Week_3_Visualization_Reporting_Report.docx`](./Week_3_Visualization_Reporting_Report.docx) – visualisation and reporting document.
- [`README_Week3.md`](./README_Week3.md) – Week 3 notes and dashboard instructions.

### Dashboard views
- Employee headcount by department.
- Average salary by department.
- Performance-rating distribution.
- Training hours versus performance rating.
- Absence days by department.
- Headcount by location.

### Viewing the dashboard
Open `HR_Analytics_Dashboard.html` in a modern web browser. It loads the cleaned CSV from this repository and uses Plotly.js and Papa Parse from public CDNs, so an internet connection is required for the dashboard to load its charts and data.

## Week 4 – HR Metrics & Predictive Analytics

Completed an exploratory classification project investigating whether the available simulated HR attributes distinguish records labelled Resigned from those labelled Active. Twenty On Leave records were excluded because their eventual outcome is unknown. The modelling sample contains 180 records (148 Active and 32 Resigned).

### Deliverables
- [Week 4 folder](./Week_4/) – all Week 4 source files and outputs.
- [Predictive analytics report](./Week_4/Week_4_HR_Predictive_Analytics_Report.md) – methodology, results, interpretation and limitations.
- [Python modelling script](./Week_4/week4_attrition_model.py) – reproducible preprocessing, training, tuning, validation, evaluation and figure-generation workflow.
- [Model evaluation JSON](./Week_4/week4_model_evaluation.json) and [cross-validation metrics](./Week_4/week4_model_metrics.csv).
- [Anonymous holdout predictions](./Week_4/week4_test_predictions.csv).
- [Week 4 README](./Week_4/README_Week4.md).

### Main result and caution
The logistic regression holdout ROC-AUC was 0.595, but mean training cross-validation ROC-AUC was 0.431, below the 0.50 no-skill reference. The small test set contains only eight resigned records. These results are unstable and do not demonstrate a reliable forward-looking attrition model. The dataset and model are educational only and must not be used for employee-level decisions. See the Week 4 report for full context.

## Tools used
- **Python:** data cleaning and statistical analysis.
- **Pandas:** data preparation and analysis.
- **Excel:** data review, validation and analysis workbooks.
- **HTML, CSS and JavaScript:** interactive dashboard.
- **Plotly.js:** data visualisation.
- **GitHub:** project version control and portfolio documentation.

## How to reproduce the work
1. Clone or download this repository.
2. Install the Python dependency with `pip install pandas` (install any additional dependencies imported by the individual scripts, if needed).
3. Run the Week 1 cleaning script to reproduce the cleaning workflow.
4. Use the cleaned CSV as the input for the Week 2 analysis.
5. Open the Week 3 HTML dashboard in a browser with an active internet connection.

## Limitations and responsible use
The dataset is fictional and intentionally designed for practice. Patterns in this sample are not necessarily representative of any real workforce. Correlation does not imply causation, and group-level summaries should not be used to make decisions about individual employees.

---

*Portfolio project – HR Data Analyst Internship, Weeks 1–3.*
