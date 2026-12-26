"""Week 2 HR statistical analysis reproducibility script.

Run with:
    pip install -r requirements.txt
    python week2_analysis_script.py

This script reads the cleaned synthetic dataset from ../Week_1.
Results are for educational exploration only and do not establish causation.
"""
from pathlib import Path

import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "Week_1" / "hr_employee_data_cleaned.csv"
df = pd.read_csv(DATA)

metrics = ["Age", "Annual_Salary_INR", "Performance_Rating", "Training_Hours", "Absence_Days"]
analysis = df.dropna(subset=metrics).copy()

print("Descriptive statistics")
print(analysis[metrics].describe().T)

print("\nSpearman rank correlations")
for x, y in [
    ("Training_Hours", "Performance_Rating"),
    ("Absence_Days", "Performance_Rating"),
    ("Annual_Salary_INR", "Performance_Rating"),
    ("Age", "Performance_Rating"),
]:
    rho, p = stats.spearmanr(analysis[x], analysis[y])
    print(f"{x} vs {y}: rho={rho:.3f}, p={p:.4f}")

print("\nOne-way ANOVA: annual salary by department")
groups = [
    group["Annual_Salary_INR"].values
    for department, group in analysis.groupby("Department")
    if department != "Unknown"
]
print(stats.f_oneway(*groups))

print("\nDepartment summary")
print(
    analysis.groupby("Department").agg(
        employee_count=("Employee_ID", "count"),
        mean_salary=("Annual_Salary_INR", "mean"),
        mean_performance=("Performance_Rating", "mean"),
    )
)
