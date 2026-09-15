# ============================================================
# STUDENT PERFORMANCE & ENGAGEMENT ANALYTICS
# STEP 2 - DATA EXPLORATION & CLEANING
# ============================================================

import os
import pandas as pd
import numpy as np


# ============================================================
# 1. PROJECT PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

RAW_DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "student_performance_data.xlsx"
)

PROCESSED_DIR = os.path.join(
    BASE_DIR,
    "data",
    "processed"
)

# Create processed folder if it does not exist
os.makedirs(PROCESSED_DIR, exist_ok=True)


# ============================================================
# 2. LOAD DATA
# ============================================================

print("=" * 60)
print("1. LOADING DATA")
print("=" * 60)

print("Excel file path:")
print(RAW_DATA_PATH)

if not os.path.exists(RAW_DATA_PATH):
    print("\nERROR: Excel file was not found!")
    print("Please make sure the file exists here:")
    print(RAW_DATA_PATH)
    raise FileNotFoundError(RAW_DATA_PATH)

df = pd.read_excel(RAW_DATA_PATH)

print("\nData loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# ============================================================
# 3. DISPLAY FIRST 5 ROWS
# ============================================================

print("\n" + "=" * 60)
print("2. FIRST 5 ROWS")
print("=" * 60)

print(df.head())


# ============================================================
# 4. DATASET INFORMATION
# ============================================================

print("\n" + "=" * 60)
print("3. DATASET INFORMATION")
print("=" * 60)

df.info()


# ============================================================
# 5. COLUMN NAMES
# ============================================================

print("\n" + "=" * 60)
print("4. COLUMN NAMES")
print("=" * 60)

for column in df.columns:
    print("-", column)


# ============================================================
# 6. MISSING VALUES
# ============================================================

print("\n" + "=" * 60)
print("5. MISSING VALUES")
print("=" * 60)

missing_values = df.isnull().sum()

print(missing_values)

print("\nTotal missing values:")
print(df.isnull().sum().sum())


# ============================================================
# 7. DUPLICATE RECORDS
# ============================================================

print("\n" + "=" * 60)
print("6. DUPLICATE RECORDS")
print("=" * 60)

duplicates = df.duplicated().sum()

print("Number of duplicate rows:", duplicates)


# ============================================================
# 8. STATISTICAL SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("7. STATISTICAL SUMMARY")
print("=" * 60)

print(df.describe())


# ============================================================
# 9. DATA TYPES
# ============================================================

print("\n" + "=" * 60)
print("8. DATA TYPES")
print("=" * 60)

print(df.dtypes)


# ============================================================
# 10. UNIQUE VALUES
# ============================================================

print("\n" + "=" * 60)
print("9. UNIQUE VALUES")
print("=" * 60)

print("\nRegions:")
print(df["Region"].unique())

print("\nSubjects:")
print(df["Subject"].unique())

print("\nEngagement Levels:")
print(df["Engagement_Level"].unique())

print("\nPerformance Levels:")
print(df["Performance_Level"].unique())

print("\nAt-Risk Values:")
print(df["At_Risk"].unique())


# ============================================================
# 11. DATA CLEANING
# ============================================================

print("\n" + "=" * 60)
print("10. DATA CLEANING")
print("=" * 60)

# Save original number of rows
original_rows = len(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Make sure Age is valid
df = df[
    (df["Age"] >= 16) &
    (df["Age"] <= 25)
]

# Make sure Percentage is between 0 and 100
df["Percentage"] = df["Percentage"].clip(0, 100)

# Make sure Video Completion Rate is between 0 and 100
df["Video_Completion_Rate"] = (
    df["Video_Completion_Rate"].clip(0, 100)
)

# Make sure Assignment Completion Rate is between 0 and 100
df["Assignment_Completion_Rate"] = (
    df["Assignment_Completion_Rate"].clip(0, 100)
)

# Make sure Attendance Rate is between 0 and 100
df["Attendance_Rate"] = (
    df["Attendance_Rate"].clip(0, 100)
)

# Make sure App Login Count is not negative
df["App_Login_Count"] = (
    df["App_Login_Count"].clip(lower=0)
)

# Make sure Study Hours are not negative
df["Study_Hours_Per_Week"] = (
    df["Study_Hours_Per_Week"].clip(lower=0)
)

print("Cleaning completed!")

print("\nOriginal rows:", original_rows)
print("Rows after cleaning:", len(df))
print("Rows removed:", original_rows - len(df))


# ============================================================
# 12. CORRELATION ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("11. CORRELATION WITH ACADEMIC PERFORMANCE")
print("=" * 60)

numeric_columns = [
    "Study_Hours_Per_Week",
    "App_Login_Count",
    "Video_Completion_Rate",
    "Assignment_Completion_Rate",
    "Attendance_Rate",
    "Previous_Score",
    "Percentage"
]

correlation_matrix = df[numeric_columns].corr()

print(
    correlation_matrix["Percentage"]
    .sort_values(ascending=False)
)


# ============================================================
# 13. AVERAGE PERFORMANCE BY SUBJECT
# ============================================================

print("\n" + "=" * 60)
print("12. AVERAGE PERFORMANCE BY SUBJECT")
print("=" * 60)

subject_performance = (
    df.groupby("Subject")["Percentage"]
    .mean()
    .sort_values(ascending=False)
)

print(subject_performance)


# ============================================================
# 14. AVERAGE PERFORMANCE BY REGION
# ============================================================

print("\n" + "=" * 60)
print("13. AVERAGE PERFORMANCE BY REGION")
print("=" * 60)

regional_performance = (
    df.groupby("Region")["Percentage"]
    .mean()
    .sort_values(ascending=False)
)

print(regional_performance)


# ============================================================
# 15. PERFORMANCE BY ENGAGEMENT LEVEL
# ============================================================

print("\n" + "=" * 60)
print("14. PERFORMANCE BY ENGAGEMENT LEVEL")
print("=" * 60)

engagement_performance = (
    df.groupby("Engagement_Level")["Percentage"]
    .agg(
        Student_Count="count",
        Average_Percentage="mean"
    )
    .sort_values(
        "Average_Percentage",
        ascending=False
    )
)

print(engagement_performance)


# ============================================================
# 16. AT-RISK STUDENTS
# ============================================================

print("\n" + "=" * 60)
print("15. AT-RISK STUDENTS")
print("=" * 60)

at_risk_summary = df["At_Risk"].value_counts()

print(at_risk_summary)

at_risk_percentage = (
    df["At_Risk"]
    .value_counts(normalize=True)
    * 100
)

print("\nAt-Risk percentage:")
print(at_risk_percentage.round(2))


# ============================================================
# 17. EXTRACT AT-RISK STUDENTS
# ============================================================

print("\n" + "=" * 60)
print("16. AT-RISK STUDENTS DATA")
print("=" * 60)

at_risk_students = df[
    df["At_Risk"] == "Yes"
].copy()

print(
    "Number of At-Risk students:",
    len(at_risk_students)
)


# ============================================================
# 18. REGIONAL SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("17. REGIONAL SUMMARY")
print("=" * 60)

regional_summary = (
    df.groupby("Region")
    .agg(
        Total_Students=("Student_ID", "count"),
        Avg_Percentage=("Percentage", "mean"),
        Avg_Login_Count=("App_Login_Count", "mean"),
        Avg_Video_Completion=(
            "Video_Completion_Rate",
            "mean"
        )
    )
    .reset_index()
)

print(regional_summary)


# ============================================================
# 19. EXPORT CLEANED DATA
# ============================================================

cleaned_path = os.path.join(
    PROCESSED_DIR,
    "cleaned_data.csv"
)

df.to_csv(
    cleaned_path,
    index=False
)

print("\nCleaned data saved to:")
print(cleaned_path)


# ============================================================
# 20. EXPORT AT-RISK STUDENTS
# ============================================================

at_risk_path = os.path.join(
    PROCESSED_DIR,
    "at_risk_students.csv"
)

at_risk_students.to_csv(
    at_risk_path,
    index=False
)

print("\nAt-Risk data saved to:")
print(at_risk_path)


# ============================================================
# 21. EXPORT REGIONAL SUMMARY
# ============================================================

regional_path = os.path.join(
    PROCESSED_DIR,
    "regional_summary.csv"
)

regional_summary.to_csv(
    regional_path,
    index=False
)

print("\nRegional summary saved to:")
print(regional_path)


# ============================================================
