import pandas as pd


def detect_dataset_type(df: pd.DataFrame):

    columns = [column.lower() for column in df.columns]

    sales_keywords = [
        "revenue",
        "sales",
        "product",
        "category",
        "units sold",
        "customer"
    ]

    hr_keywords = [
        "employee",
        "salary",
        "department",
        "age",
        "experience"
    ]

    finance_keywords = [
        "expense",
        "profit",
        "loss",
        "income",
        "balance"
    ]

    marketing_keywords = [
        "campaign",
        "clicks",
        "impressions",
        "ctr",
        "conversion"
    ]

    inventory_keywords = [
        "stock",
        "inventory",
        "warehouse",
        "supplier",
        "quantity"
    ]

    def score(keyword_list):
        return sum(
            keyword in columns
            for keyword in keyword_list
        )

    scores = {
        "Sales": score(sales_keywords),
        "HR": score(hr_keywords),
        "Finance": score(finance_keywords),
        "Marketing": score(marketing_keywords),
        "Inventory": score(inventory_keywords)
    }

    dataset_type = max(scores, key=scores.get)

    if scores[dataset_type] == 0:
        dataset_type = "Generic"

    return dataset_type
