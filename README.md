# HR Data Analyst Internship Portfolio

A four-week HR analytics project using a **simulated dataset of 200 fictional employee records**. This repository documents the workflow from data collection and cleaning through statistical analysis, dashboard reporting and exploratory predictive modelling.

> **Data note:** All employee records are synthetic and intended for educational demonstration only. They do not describe a real employer or real people.

## Project roadmap

| Week | Focus | Folder |
|---|---|---|
| 1 | Data collection and preparation | [Week_1](./Week_1/) |
| 2 | Statistical analysis and trend identification | [Week_2](./Week_2/) |
| 3 | Data visualization and reporting | [Week_3](./Week_3/) |
| 4 | HR metrics and predictive analytics | [Week_4](./Week_4/) |

Each week has its own README describing the task, files, methods and how to use the deliverables.

## Week 1 – Data Collection & Preparation

Prepared the simulated HR dataset by identifying data-quality issues, standardising fields and validating the cleaned output.

**Key deliverables**
- [Week 1 README](./Week_1/README_Week1.md)
- [Raw employee dataset](./Week_1/hr_employee_data_raw.csv)
- [Cleaned employee dataset](./Week_1/hr_employee_data_cleaned.csv)
- [Excel cleaning workbook](./Week_1/HR_Data_Cleaning_Workbook.xlsx)
- [Data cleaning report](./Week_1/Week_1_HR_Data_Cleaning_Report.docx)
- [Python cleaning script](./Week_1/clean_hr_data.py)

The cleaning workflow includes duplicate removal, categorical standardisation, date parsing, numeric range validation, missing-value handling and post-cleaning checks. The raw dataset contains 205 rows; five exact duplicate rows were removed, leaving 200 cleaned records.

## Week 2 – Statistical Analysis & Trend Identification

Explored descriptive statistics, distributions, correlations and salary differences across departments using the cleaned Week 1 dataset.

**Key deliverables**
- [Week 2 README](./Week_2/README_Week2.md)
- [Statistical analysis workbook](./Week_2/Week_2_HR_Statistical_Analysis.xlsx)
- [Statistical analysis report](./Week_2/Week_2_Statistical_Analysis_Report.docx)
- [Python analysis script](./Week_2/week2_analysis_script.py)
- [Python dependencies](./Week_2/requirements.txt)

The analysis includes descriptive summaries, histograms, a salary box plot, scatter plots, Spearman correlations and a one-way ANOVA for salary by department. The results are exploratory associations in synthetic data and do not establish causation.

## Week 3 – Data Visualization & Reporting

Translated the earlier analysis into a dashboard designed to communicate workforce metrics to a non-technical HR audience.

**Key deliverables**
- [Week 3 README](./Week_3/README_Week3.md)
- [Interactive HR Analytics Dashboard](./Week_3/HR_Analytics_Dashboard.html)
- [Dashboard analysis workbook](./Week_3/Week_3_HR_Dashboard_Data.xlsx)
- [Visualization and reporting document](./Week_3/Week_3_Visualization_Reporting_Report.docx)

The dashboard includes headcount by department, average salary, performance-rating distribution, training versus performance, absence days and employee location. It reads the cleaned dataset from the Week 1 folder and uses Plotly.js and Papa Parse from public CDNs, so an internet connection is required.

## Week 4 – HR Metrics & Predictive Analytics

Completed an exploratory classification exercise investigating whether available HR attributes distinguish records labelled Resigned from those labelled Active.

**Key deliverables**
- [Week 4 README](./Week_4/README_Week4.md)
- [Predictive analytics report](./Week_4/Week_4_HR_Predictive_Analytics_Report.md)
- [Python modelling script](./Week_4/week4_attrition_model.py)
- [Model evaluation JSON](./Week_4/week4_model_evaluation.json)
- [Cross-validation metrics](./Week_4/week4_model_metrics.csv)
- [Anonymous holdout predictions](./Week_4/week4_test_predictions.csv)
- [Python dependencies](./Week_4/requirements.txt)

The modelling sample contains 180 records after excluding 20 employees marked On Leave because their eventual outcome is unknown. The logistic regression model achieved a holdout ROC-AUC of 0.595, while mean training cross-validation ROC-AUC was 0.431. The small sample and unstable validation results do not demonstrate reliable predictive value. This is an educational exercise, not a forward-looking employee risk model.

## Tools used

- **Excel:** data review, cleaning log, statistical summaries and analysis workbooks.
- **Python:** data preparation, statistical analysis and predictive modelling.
- **Pandas, SciPy, NumPy and scikit-learn:** data analysis and machine learning.
- **HTML, CSS, JavaScript and Plotly.js:** interactive dashboard.
- **GitHub:** version control and project documentation.

## Reproducibility

Each weekly folder contains its own README and relevant source files. Check the instructions in that folder before running scripts. Week 2 and Week 4 scripts use the cleaned Week 1 dataset or a reproducible copy of it. Some dashboard and chart functionality uses public CDN resources and requires an internet connection.

## Limitations and responsible use

All results are based on a small, simulated dataset. Patterns may not represent real organisations or workforces. Correlation does not imply causation, group averages are not individual assessments, and the Week 4 model is not reliable for operational use. Do not use this project or its model outputs to make hiring, promotion, disciplinary, termination or employee-monitoring decisions.

---

*HR Data Analyst Internship – four-week learning portfolio.*
