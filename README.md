# HR Data Analyst Internship – Week 1
## Data Collection & Preparation

This repository contains a simulated HR employee dataset and a documented cleaning workflow.

### Files
- `hr_employee_data_raw.csv`: raw simulated data with intentional quality issues
- `hr_employee_data_cleaned.csv`: cleaned dataset
- `HR_Data_Cleaning_Workbook.xlsx`: raw/cleaned sheets, cleaning log and validation summary
- `Week_1_HR_Data_Cleaning_Report.docx`: project report
- `clean_hr_data.py`: reproducible Python cleaning script

### Dataset
The dataset is synthetic and contains fictional employee records. It is not real company or personal data.

### Cleaning steps
1. Remove exact duplicate rows.
2. Standardise categorical text.
3. Parse hire dates.
4. Validate numeric ranges.
5. Impute missing numeric values using medians.
6. Label missing categories and invalid email values as `Unknown`.
7. Validate row counts, unique IDs and summary statistics.

### Results
- Raw rows: 205
- Exact duplicate rows removed: 5
- Cleaned rows: 200
- Unique employee IDs: 200
- Null values after cleaning: 0

### Reproduce
Install dependencies with `pip install pandas` and run:
`python clean_hr_data.py`

This project is for educational demonstration only.
