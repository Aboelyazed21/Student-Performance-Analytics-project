# ============================================================
# STUDENT PERFORMANCE & ENGAGEMENT ANALYTICS
# STEP 3 - SQL ANALYSIS
# ============================================================

import os
import sqlite3
import pandas as pd


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "cleaned_data.csv"
)

SQL_PATH = os.path.join(
    BASE_DIR,
    "sql",
    "analysis_queries.sql"
)

DB_DIR = os.path.join(
    BASE_DIR,
    "data"
)

DB_PATH = os.path.join(
    DB_DIR,
    "students.db"
)

os.makedirs(DB_DIR, exist_ok=True)


# ============================================================
# 2. LOAD CLEANED DATA
# ============================================================

print("=" * 60)
print("LOADING CLEANED DATA")
print("=" * 60)

df = pd.read_csv(DATA_PATH)

print("Rows:", len(df))
print("Columns:", len(df.columns))


# ============================================================
# 3. CREATE SQLITE DATABASE
# ============================================================

print("\n" + "=" * 60)
print("CREATING SQLITE DATABASE")
print("=" * 60)

connection = sqlite3.connect(DB_PATH)

df.to_sql(
    "students",
    connection,
    if_exists="replace",
    index=False
)

print("SQLite database created successfully!")
print(DB_PATH)


# ============================================================
# 4. TEST DATABASE
# ============================================================

print("\n" + "=" * 60)
print("TEST DATABASE")
print("=" * 60)

test_query = """
SELECT
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students;
"""

result = pd.read_sql_query(test_query, connection)
print(result)


# ============================================================
# 5. QUERY - BASIC OVERVIEW
# ============================================================

print("\n" + "=" * 60)
print("QUERY 1 - BASIC OVERVIEW")
print("=" * 60)

query = """
SELECT
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage,
    ROUND(AVG(App_Login_Count), 2) AS avg_login_count,
    ROUND(AVG(Video_Completion_Rate), 2) AS avg_video_completion,
    ROUND(AVG(Attendance_Rate), 2) AS avg_attendance
FROM students;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 6. QUERY - ENGAGEMENT ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("QUERY 2 - ENGAGEMENT ANALYSIS")
print("=" * 60)

query = """
SELECT
    Engagement_Level,
    COUNT(*) AS student_count,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Engagement_Level
ORDER BY avg_percentage DESC;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 7. QUERY - SUBJECT PERFORMANCE
# ============================================================

print("\n" + "=" * 60)
print("QUERY 3 - SUBJECT PERFORMANCE")
print("=" * 60)

query = """
SELECT
    Subject,
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Subject
ORDER BY avg_percentage DESC;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 8. QUERY - REGIONAL PERFORMANCE
# ============================================================

print("\n" + "=" * 60)
print("QUERY 4 - REGIONAL PERFORMANCE")
print("=" * 60)

query = """
SELECT
    Region,
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Region
ORDER BY avg_percentage DESC;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 9. QUERY - REGIONAL PERFORMANCE GAP
#    CTE
# ============================================================

print("\n" + "=" * 60)
print("QUERY 5 - REGIONAL PERFORMANCE GAP")
print("=" * 60)

query = """
WITH regional_performance AS (
    SELECT
        Region,
        AVG(Percentage) AS avg_percentage
    FROM students
    GROUP BY Region
)

SELECT
    ROUND(
        MAX(avg_percentage) - MIN(avg_percentage),
        2
    ) AS performance_gap
FROM regional_performance;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 10. QUERY - AT-RISK ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("QUERY 6 - AT-RISK ANALYSIS")
print("=" * 60)

query = """
SELECT
    At_Risk,
    COUNT(*) AS student_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM students),
        2
    ) AS percentage_of_students
FROM students
GROUP BY At_Risk
ORDER BY student_count DESC;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 11. QUERY - REGION RANKING
#     WINDOW FUNCTION
# ============================================================

print("\n" + "=" * 60)
print("QUERY 7 - REGION RANKING")
print("=" * 60)

query = """
WITH regional_performance AS (
    SELECT
        Region,
        AVG(Percentage) AS avg_percentage
    FROM students
    GROUP BY Region
)

SELECT
    Region,
    ROUND(avg_percentage, 2) AS avg_percentage,
    RANK() OVER (
        ORDER BY avg_percentage DESC
    ) AS region_rank
FROM regional_performance
ORDER BY region_rank;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 12. QUERY - BEST SUBJECT PER REGION
#     WINDOW FUNCTION
# ============================================================

print("\n" + "=" * 60)
print("QUERY 8 - BEST SUBJECT PER REGION")
print("=" * 60)

query = """
WITH subject_region AS (
    SELECT
        Region,
        Subject,
        AVG(Percentage) AS avg_percentage
    FROM students
    GROUP BY Region, Subject
),

ranked_subjects AS (
    SELECT
        Region,
        Subject,
        avg_percentage,
        RANK() OVER (
            PARTITION BY Region
            ORDER BY avg_percentage DESC
        ) AS performance_rank
    FROM subject_region
)

SELECT
    Region,
    Subject,
    ROUND(avg_percentage, 2) AS avg_percentage
FROM ranked_subjects
WHERE performance_rank = 1
ORDER BY Region;
"""

result = pd.read_sql_query(query, connection)
print(result)


# ============================================================
# 13. EXPORT SQL-READY DATA
# ============================================================

sql_ready_path = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "sql_ready_data.csv"
)

df.to_csv(
    sql_ready_path,
    index=False
)

print("\nSQL-ready data saved to:")
print(sql_ready_path)


# ============================================================
# 14. CLOSE DATABASE
# ============================================================

connection.close()

print("\n" + "=" * 60)
print("SQL ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 60)

print("\nDatabase created:")
print(DB_PATH)

print("\nSQL file:")
print(SQL_PATH)
