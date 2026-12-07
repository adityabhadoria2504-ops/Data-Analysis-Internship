import pandas as pd

raw = pd.read_csv("hr_employee_data_raw.csv")
df = raw.drop_duplicates().copy()

for col in ["Department", "Employment_Status", "Gender", "Location", "Job_Role"]:
    df[col] = df[col].astype("string").str.strip()

df["Department"] = df["Department"].str.lower().map({
    "human resources":"Human Resources", "finance":"Finance", "sales":"Sales",
    "it":"IT", "operations":"Operations", "marketing":"Marketing"
}).fillna(df["Department"].str.title())

df["Employment_Status"] = df["Employment_Status"].str.lower().map({
    "active":"Active", "on leave":"On Leave", "resigned":"Resigned"
}).fillna(df["Employment_Status"].str.title())

df["Gender"] = df["Gender"].str.lower().map({
    "female":"Female", "male":"Male", "non-binary":"Non-binary"
}).fillna(df["Gender"].str.title())

df["Hire_Date"] = pd.to_datetime(df["Hire_Date"], errors="coerce", dayfirst=True)

numeric_ranges = {
    "Age": (18, 65),
    "Performance_Rating": (1, 5),
}
for col in ["Age", "Annual_Salary_INR", "Performance_Rating", "Training_Hours", "Absence_Days"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

for col, (low, high) in numeric_ranges.items():
    df.loc[~df[col].between(low, high), col] = pd.NA
df.loc[df["Annual_Salary_INR"] <= 0, "Annual_Salary_INR"] = pd.NA
df.loc[df["Training_Hours"] < 0, "Training_Hours"] = pd.NA
df.loc[df["Absence_Days"] < 0, "Absence_Days"] = pd.NA

for col in ["Department", "Employment_Status", "Gender", "Location", "Job_Role"]:
    df[col] = df[col].fillna("Unknown")
for col in ["Age", "Annual_Salary_INR", "Performance_Rating", "Training_Hours", "Absence_Days"]:
    df[col] = df[col].fillna(df[col].median())

email_ok = df["Email"].astype(str).str.match(r"^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$")
df.loc[~email_ok, "Email"] = "Unknown"
df["Hire_Date"] = df["Hire_Date"].dt.strftime("%Y-%m-%d").fillna("Unknown")
df.to_csv("hr_employee_data_cleaned_reproduced.csv", index=False)
print("Cleaned rows:", len(df))
print("Unique employee IDs:", df["Employee_ID"].nunique())
print("Null values:", int(df.isna().sum().sum()))
