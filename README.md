# Student Performance & Engagement Analytics

##  Overview

This project analyzes student performance and engagement data for an EdTech platform.

The dataset contains 40,000 student records with academic, engagement, and demographic information.

The goal is to identify factors related to student success, understand engagement patterns, compare performance across subjects and regions, and identify students who may be at risk.

---

##  Business Questions

The project focuses on four main questions:

1. How does student engagement, including app login count and video completion rate, relate to academic performance?
2. Which subjects and regions show the biggest performance gaps?
3. Can at-risk students be identified early based on their engagement patterns?
4. What does an interactive dashboard look like for tracking these KPIs?

---

##  Tech Stack

- **Excel** – Initial data review
- **Python** – Data cleaning and exploratory analysis
- **Pandas** – Data manipulation
- **NumPy** – Numerical analysis
- **Matplotlib / Seaborn** – Data visualization
- **SQL / SQLite** – Analytical queries
- **Power BI** – Interactive dashboard
- **DAX** – Measures and KPIs
- **Git / GitHub** – Version control

---

# Project Structure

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
│   ├── 02_sql_analysis.py
│   └── 03_visualization_export.ipynb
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