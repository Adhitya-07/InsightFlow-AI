from datetime import datetime


def generate_report(summary: dict, insights: str):

    report = f"""
# InsightFlow AI Report

Generated:

{datetime.now()}

------------------------------------

DATASET SUMMARY

Rows:
{summary['rows']}

Columns:
{summary['columns']}

Column Names:

{summary['column_names']}

------------------------------------

AI BUSINESS INSIGHTS

{insights}

------------------------------------

Generated using

InsightFlow AI
Google ADK
Gemini 2.5 Flash
"""

    with open(
        "reports/business_report.md",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    return "reports/business_report.md"