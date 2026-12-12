# Student performance and engagement analytics

A 40,000-record analysis of how engagement tracks with student performance, from cleaning and SQL through to a Power BI dashboard and a written report.

**Dataset:** 40,000 synthetic student records, 15 fields (region, subject, age, gender, study hours, app logins, video completion, assignment completion, attendance, previous score, percentage). Synthetic is stated up front because it changes what the findings mean: this is a methods project, not a claim about real students.

**Headline numbers** (from `docs/project_report.md`):

| Metric | Value |
| --- | --- |
| Records | 40,000 |
| Average academic percentage | 60.04% |
| Students flagged at risk | 4,594 |
| High-engagement share | 15.56% |

## The four questions

1. How do app logins and video completion relate to academic performance?
2. Which subjects and regions show the biggest performance gaps?
3. Can at-risk students be identified from their engagement pattern?
4. What does a dashboard for tracking these KPIs look like?

## What is in here

```text
data/raw/student_performance_data.xlsx   the source workbook
data/processed/                          cleaned CSV, SQLite database, charts, at-risk export
notebooks/01_data_exploration.py         cleaning and profiling
notebooks/02_sql_analysis.py             the SQL layer, run against SQLite
notebooks/03_visualization_export.ipynb  charts and the at-risk export
sql/analysis_queries.sql                 every query, commented, in order
powerbi/student_dashboard.pbix           the dashboard file
docs/project_report.md                   the written report with the findings
images/, data/processed/*.png            the charts, exported
```

## Run it

```bash
pip install -r requirements.txt
python notebooks/01_data_exploration.py
python notebooks/02_sql_analysis.py
jupyter notebook notebooks/03_visualization_export.ipynb
```

The Power BI file needs Power BI Desktop. Everything the dashboard shows is also exported as PNG under `data/processed/` and described in `docs/project_report.md`, so it can be read without it.

## What the analysis shows, and what it does not

Engagement measures move with academic percentage in this dataset, and the at-risk segmentation is built on that. The relationships are **correlational**: nothing here identifies a cause, the data is synthetic, and a real deployment would need a held-out cohort and a proper model before anyone acted on a flag. The next step I would take is a simple classifier with a holdout split, then a check on whether engagement predicts performance or the other way round.

## License

MIT, see [LICENSE](LICENSE).
