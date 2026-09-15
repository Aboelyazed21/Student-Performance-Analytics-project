-- ============================================================
-- STUDENT PERFORMANCE & ENGAGEMENT ANALYTICS
-- STEP 3 - SQL ANALYSIS
-- SQLite
-- ============================================================


-- ============================================================
-- QUERY 1
-- Basic dataset overview
-- ============================================================

SELECT
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage,
    ROUND(AVG(App_Login_Count), 2) AS avg_login_count,
    ROUND(AVG(Video_Completion_Rate), 2) AS avg_video_completion,
    ROUND(AVG(Attendance_Rate), 2) AS avg_attendance
FROM students;


-- ============================================================
-- QUERY 2
-- Students by engagement level
-- ============================================================

SELECT
    Engagement_Level,
    COUNT(*) AS student_count,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Engagement_Level
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 3
-- Engagement level and performance
-- ============================================================

SELECT
    Engagement_Level,
    COUNT(*) AS total_students,
    ROUND(AVG(App_Login_Count), 2) AS avg_logins,
    ROUND(AVG(Video_Completion_Rate), 2) AS avg_video_completion,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Engagement_Level
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 4
-- Average performance by subject
-- ============================================================

SELECT
    Subject,
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Subject
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 5
-- Average performance by region
-- ============================================================

SELECT
    Region,
    COUNT(*) AS total_students,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Region
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 6
-- Performance gap between highest and lowest region
-- ============================================================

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


-- ============================================================
-- QUERY 7
-- Best and worst performing subjects
-- ============================================================

WITH subject_performance AS (
    SELECT
        Subject,
        AVG(Percentage) AS avg_percentage
    FROM students
    GROUP BY Subject
)

SELECT
    Subject,
    ROUND(avg_percentage, 2) AS avg_percentage
FROM subject_performance
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 8
-- At-Risk students
-- ============================================================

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


-- ============================================================
-- QUERY 9
-- At-Risk students by region
-- ============================================================

SELECT
    Region,
    COUNT(*) AS at_risk_students
FROM students
WHERE At_Risk = 'Yes'
GROUP BY Region
ORDER BY at_risk_students DESC;


-- ============================================================
-- QUERY 10
-- At-Risk students by subject
-- ============================================================

SELECT
    Subject,
    COUNT(*) AS at_risk_students
FROM students
WHERE At_Risk = 'Yes'
GROUP BY Subject
ORDER BY at_risk_students DESC;


-- ============================================================
-- QUERY 11
-- Low engagement students below average performance
-- ============================================================

SELECT
    Student_ID,
    Region,
    Subject,
    App_Login_Count,
    Video_Completion_Rate,
    Percentage,
    Engagement_Level
FROM students
WHERE Engagement_Level = 'Low'
  AND Percentage < (
      SELECT AVG(Percentage)
      FROM students
  )
ORDER BY Percentage ASC;


-- ============================================================
-- QUERY 12
-- Average performance by gender
-- ============================================================

SELECT
    Gender,
    COUNT(*) AS student_count,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Gender
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 13
-- Performance by subject and region
-- ============================================================

SELECT
    Subject,
    Region,
    COUNT(*) AS student_count,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Subject, Region
ORDER BY Subject, avg_percentage DESC;


-- ============================================================
-- QUERY 14
-- Find the highest-performing subject in each region
-- Window Function
-- ============================================================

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


-- ============================================================
-- QUERY 15
-- Rank regions by average performance
-- Window Function
-- ============================================================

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


-- ============================================================
-- QUERY 16
-- Rank students within each region
-- Window Function
-- ============================================================

SELECT
    Student_ID,
    Region,
    Subject,
    Percentage,
    RANK() OVER (
        PARTITION BY Region
        ORDER BY Percentage DESC
    ) AS student_rank_in_region
FROM students
ORDER BY Region, student_rank_in_region
LIMIT 100;


-- ============================================================
-- QUERY 17
-- Performance category using CASE
-- ============================================================

SELECT
    Performance_Level,
    COUNT(*) AS student_count,
    ROUND(AVG(Percentage), 2) AS avg_percentage
FROM students
GROUP BY Performance_Level
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 18
-- High engagement students with strong performance
-- ============================================================

SELECT
    COUNT(*) AS high_engagement_high_performance
FROM students
WHERE Engagement_Level = 'High'
  AND Percentage >= 70;


-- ============================================================
-- QUERY 19
-- Compare high vs low engagement performance
-- ============================================================

SELECT
    Engagement_Level,
    COUNT(*) AS student_count,
    ROUND(AVG(Percentage), 2) AS avg_percentage,
    ROUND(AVG(App_Login_Count), 2) AS avg_logins,
    ROUND(AVG(Video_Completion_Rate), 2) AS avg_video_completion
FROM students
WHERE Engagement_Level IN ('High', 'Low')
GROUP BY Engagement_Level
ORDER BY avg_percentage DESC;


-- ============================================================
-- QUERY 20
-- Business Question:
-- Identify students needing early intervention
-- ============================================================

SELECT
    Student_ID,
    Region,
    Subject,
    App_Login_Count,
    Video_Completion_Rate,
    Assignment_Completion_Rate,
    Attendance_Rate,
    Percentage,
    Engagement_Level,
    At_Risk
FROM students
WHERE Engagement_Level = 'Low'
  AND (
      App_Login_Count < 10
      OR Video_Completion_Rate < 40
  )
ORDER BY Percentage ASC;