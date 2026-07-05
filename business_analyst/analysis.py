import pandas as pd
from business_analyst.prompts import EXECUTIVE_SUMMARY_PROMPT


def create_business_prompt(summary: dict, question: str) -> str:
    """Create the prompt sent to Gemini."""

    dataset_type = summary.get("dataset_type", "Unknown")

    return f"""
{EXECUTIVE_SUMMARY_PROMPT}

Dataset Type:
{dataset_type}

Dataset Summary:
{summary}

User Question:
{question}
"""


def create_auto_summary(summary: dict) -> str:
    """Generate an automatic executive summary."""

    dataset_type = summary.get("dataset_type", "Unknown")

    return f"""
{EXECUTIVE_SUMMARY_PROMPT}

Dataset Type:
{dataset_type}

Dataset Summary:
{summary}

Generate a professional executive summary with:

1. Executive Summary
2. Key Findings
3. Risks
4. Recommendations
"""


def calculate_kpis(df: pd.DataFrame) -> dict:
    """Calculate KPIs for a sales dataset."""

    kpis = {}

    if "Revenue" in df.columns:
        kpis["Total Revenue"] = int(df["Revenue"].sum())
        kpis["Average Revenue"] = round(df["Revenue"].mean(), 2)

    if "Units Sold" in df.columns:
        kpis["Total Units Sold"] = int(df["Units Sold"].sum())

    if {"Product", "Revenue"}.issubset(df.columns):
        revenue = df.groupby("Product")["Revenue"].sum()
        if not revenue.empty:
            kpis["Top Product"] = revenue.idxmax()

    if {"Category", "Revenue"}.issubset(df.columns):
        category = df.groupby("Category")["Revenue"].sum()
        if not category.empty:
            kpis["Top Category"] = category.idxmax()

    return kpis