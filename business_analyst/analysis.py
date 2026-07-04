from business_analyst.prompts import BUSINESS_ANALYSIS_PROMPT


def create_business_prompt(summary: dict) -> str:
    return f"""
{BUSINESS_ANALYSIS_PROMPT}

Dataset Summary:

{summary}
"""