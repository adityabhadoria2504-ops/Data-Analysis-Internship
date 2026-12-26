# Week 2 – HR Statistical Analysis

## Objective
Use the cleaned Week 1 employee dataset to explore workforce distributions, summary statistics, relationships between HR metrics and possible differences across departments.

## Files
- `Week_2_HR_Statistical_Analysis.xlsx` – statistical analysis workbook and summarized outputs.
- `Week_2_Statistical_Analysis_Report.docx` – written report, charts, interpretation and limitations.
- `week2_analysis_script.py` – reproducible Python analysis script.
- `requirements.txt` – required Python packages.

The input data is `../Week_1/hr_employee_data_cleaned.csv`.

## Methods
- Descriptive statistics for age, annual salary, performance rating, training hours and absence days.
- Histograms, a salary-by-department box plot and scatter plots for selected HR metric pairs.
- Spearman rank correlations to explore monotonic relationships.
- One-way ANOVA to compare average annual salary across departments (excluding the `Unknown` department).

## Selected findings
- Training hours and performance rating: Spearman rho = -0.183, p = 0.0094.
- Annual salary by department: one-way ANOVA F = 1.859, p = 0.1035.

These are exploratory results from fictional data. A statistically significant bivariate association is not evidence of causation and may reflect confounding variables, sampling choices or synthetic data-generation rules.

## Reproduce
1. Install Python.
2. From this folder, run `pip install -r requirements.txt`.
3. Run `python week2_analysis_script.py`.

The script reads the cleaned CSV from the Week 1 folder. Review the report for the method rationale, visual interpretation, potential confounders and limitations.

## Responsible interpretation
Department-level averages are not like-for-like comparisons. Correlations do not establish causal effects, and no individual employee decisions should be made from these synthetic results.
