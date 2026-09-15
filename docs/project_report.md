# Student Performance & Engagement Analytics

## 1. Executive Summary

This project analyzes the performance and engagement of 40,000 student records for an EdTech platform. The analysis combines Python, SQL, and Power BI to understand the factors related to academic performance, student engagement, and early identification of at-risk students.

The Power BI dashboard provides an interactive view of the main KPIs, engagement patterns, academic performance, regional differences, and at-risk students.

The analysis shows an overall average academic percentage of approximately 60.04%, while 4,594 students were identified as at-risk. High-engagement students represent approximately 15.56% of the dataset.

---

## 2. Problem Statement

The objective of this project is to analyze student academic performance and engagement behavior and provide useful insights for an EdTech company.

The analysis focuses on four main business questions:

1. How does student engagement, including app logins and video completion, relate to academic performance?
2. Which subjects and regions show the biggest performance gaps?
3. Can at-risk students be identified using their engagement patterns?
4. How can an interactive dashboard help stakeholders monitor student performance?

---

## 3. Data Description

The dataset contains 40,000 synthetic student records.

The dataset includes information related to:

- Student ID
- Age
- Gender
- Region
- Subject
- Academic Percentage
- Previous Score
- Performance Level
- Performance Gap
- App Login Count
- Video Completion Rate
- Attendance Rate
- Assignment Completion Rate
- Study Hours Per Week
- Engagement Level
- At-Risk Status

The original dataset was provided as an Excel file and was processed and cleaned before analysis.

---

## 4. Methodology

### Data Preparation

Python was used to explore and prepare the dataset. The data was cleaned and exported into processed CSV files for further analysis.

### Exploratory Data Analysis

Exploratory analysis was performed to understand:

- Academic performance distribution
- Student engagement levels
- Regional performance
- Subject performance
- At-risk student distribution
- Relationships between engagement and academic performance

### SQL Analysis

SQLite was used to perform analytical queries on the processed dataset.

SQL analysis was used to summarize student performance, engagement, regional results, and at-risk students.

### Power BI

Power BI was used to create an interactive dashboard containing:

- KPI cards
- Academic performance charts
- Engagement analysis
- Regional analysis
- Performance-level analysis
- At-risk student analysis
- Detailed student table

The dashboard consists of four main pages:

1. Overview
2. Engagement Analysis
3. Performance Analysis
4. At-Risk Students Analysis

---

## 5. Key Insights

### Overall Performance

The dashboard shows an overall average academic percentage of approximately 60.04%.

### Student Population

The dataset contains approximately 40K student records.

### High Engagement

High-engagement students represent approximately 15.56% of the student population.

### At-Risk Students

The dashboard identifies 4,594 students as at-risk.

### Engagement and Performance

The engagement analysis shows differences in academic performance across High, Medium, and Low engagement levels. High-engagement students show the highest average percentage among the three engagement categories.

### Performance Levels

The Performance Analysis dashboard shows clear differences in average percentage across performance levels, with Excellent and Good students achieving higher average percentages than students classified as Average or Needs Improvement.

### Regional Performance

Average academic performance is relatively close across the five regions, while the At-Risk Students Analysis shows differences in the number of at-risk students between regions.

### At-Risk Student Profiles

The detailed at-risk student table allows stakeholders to examine individual students using Student ID, Region, Engagement Level, Percentage, App Login Count, Attendance Rate, and Performance Level.

---

## 6. Recommendations

Based on the analysis, the following actions are recommended:

1. Monitor students with low engagement levels and declining academic performance.
2. Encourage students to increase platform usage and video completion.
3. Provide targeted academic support to students classified as Average or Needs Improvement.
4. Use the at-risk dashboard to identify students who may require early intervention.
5. Compare regional performance regularly to identify areas that may need additional support.
6. Track engagement and academic KPIs over time to evaluate the effectiveness of intervention programs.

---

## 7. Dashboard

The Power BI dashboard provides an interactive interface for stakeholders to monitor student performance and engagement.

The dashboard includes:

- Total Students
- Average Percentage
- High Engagement Percentage
- At-Risk Count
- Academic Performance by Engagement Level
- Average Percentage by Region
- Engagement distribution
- Performance-level analysis
- At-risk students by region
- At-risk students by engagement level
- At-risk students by performance level
- Detailed at-risk student records

---

## 8. Project Structure

```text
student-performance-analytics/
│
├── data/
│   ├── raw/
│   │   └── student_performance_data.xlsx
│   │
│   └── processed/
│       ├── cleaned_data.csv
│       ├── sql_ready_data.csv
│       ├── at_risk_students.csv
│       └── regional_summary.csv
│
├── notebooks/
│   ├── 01_data_exploration.py
│   └── 02_sql_analysis.py
│
├── sql/
│   └── analysis_queries.sql
│
├── powerbi/
│   └── student_dashboard.pbix
│
├── presentation/
│   └── Student_Performance_Analytics.pptx
│
├── docs/
│   └── project_report.md
│
└── README.md