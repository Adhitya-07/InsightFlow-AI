import pandas as pd

from business_analyst.prompts import EXECUTIVE_SUMMARY_PROMPT


def create_business_prompt(summary: dict, question: str):

    return f"""
{EXECUTIVE_SUMMARY_PROMPT}

Dataset Type:

{summary.get("dataset_type","Unknown")}

Dataset Summary

{summary}

User Question

{question}
"""


def create_auto_summary(summary: dict):

    return f"""
{EXECUTIVE_SUMMARY_PROMPT}

Dataset Type

{summary.get("dataset_type","Unknown")}

Dataset Summary

{summary}

Generate the report automatically.
"""


def calculate_kpis(df: pd.DataFrame):

    kpis = {}

    if "Revenue" in df.columns:
        kpis["Total Revenue"] = df["Revenue"].sum()
        kpis["Average Revenue"] = round(df["Revenue"].mean(), 2)

    if "Units Sold" in df.columns:
        kpis["Total Units Sold"] = df["Units Sold"].sum()

    if "Product" in df.columns and "Revenue" in df.columns:
        revenue = df.groupby("Product")["Revenue"].sum()
        kpis["Top Product"] = revenue.idxmax()

    if "Category" in df.columns and "Revenue" in df.columns:
        category = df.groupby("Category")["Revenue"].sum()
        kpis["Top Category"] = category.idxmax()

    return kpis