import pandas as pd


DATASET_KEYWORDS = {
    "Sales": [
        "revenue",
        "sales",
        "product",
        "category",
        "units sold",
        "customer",
    ],
    "HR": [
        "employee",
        "salary",
        "department",
        "experience",
        "designation",
    ],
    "Finance": [
        "profit",
        "expense",
        "income",
        "balance",
        "cost",
    ],
    "Marketing": [
        "campaign",
        "clicks",
        "impressions",
        "conversion",
        "ctr",
    ],
    "Inventory": [
        "inventory",
        "stock",
        "warehouse",
        "supplier",
        "quantity",
    ],
}


def detect_dataset_type(df: pd.DataFrame) -> str:
    """
    Detect the business dataset type based on column names.
    """

    columns = [column.strip().lower() for column in df.columns]

    scores = {}

    for dataset_type, keywords in DATASET_KEYWORDS.items():
        scores[dataset_type] = sum(
            keyword in columns
            for keyword in keywords
        )

    detected_type = max(scores, key=scores.get)

    if scores[detected_type] == 0:
        return "Generic"

    return detected_type