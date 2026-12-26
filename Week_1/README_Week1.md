# Week 1 – Data Collection & Preparation

## Objective
Prepare a structured HR dataset from a simulated employee file, identify data-quality issues, clean the fields and validate the resulting data.

## Dataset
The project begins with 205 simulated employee rows containing intentional quality issues. Five exact duplicate rows were removed, leaving 200 cleaned records. All employee records are fictional.

## Files
- `hr_employee_data_raw.csv` – original simulated dataset with intentional data-quality issues.
- `hr_employee_data_cleaned.csv` – cleaned dataset used in Weeks 2 and 3.
- `HR_Data_Cleaning_Workbook.xlsx` – workbook containing raw/cleaned data, a cleaning log and validation checks.
- `Week_1_HR_Data_Cleaning_Report.docx` – written methodology and findings.
- `clean_hr_data.py` – Python script that reproduces the cleaning workflow and exports `hr_employee_data_cleaned_reproduced.csv`.

## Cleaning workflow
1. Remove exact duplicate rows.
2. Standardise categorical text for department, employment status, gender, location and job role.
3. Parse hire dates and coerce invalid dates to missing values.
4. Convert numeric columns and validate sensible ranges.
5. Replace missing numeric values with column medians.
6. Label missing categorical values and invalid email values as `Unknown`.
7. Export the cleaned dataset and review row counts, unique employee IDs and remaining null values.

## Reproduce
1. Install Python and pandas: `pip install pandas`.
2. Keep the script and `hr_employee_data_raw.csv` in the same folder.
3. Run `python clean_hr_data.py`.
4. Compare the generated `hr_employee_data_cleaned_reproduced.csv` with the supplied `hr_employee_data_cleaned.csv`.

## Validation summary
- Raw rows: 205
- Exact duplicate rows removed: 5
- Cleaned rows: 200
- Unique employee IDs: 200

## Limitations
This is a synthetic training dataset. Cleaning decisions such as median imputation and use of an `Unknown` category are documented for demonstration; a real HR data project would require validation with data owners and context-specific rules.
