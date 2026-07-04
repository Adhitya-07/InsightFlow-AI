import pandas as pd


def get_dataset_summary(file_path: str) -> dict:
    """
    Reads a CSV file and returns a detailed summary.
    """

    df = pd.read_csv(file_path)

    summary = {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "sample_data": df.head(5).to_dict(orient="records"),
        "numerical_statistics": df.describe(include="all").fillna("").to_dict(),
    }

    return summary


def analyze_sales_dataset() -> dict:
    """
    Reads the default sample sales dataset.
    """

    return get_dataset_summary("data/sales.csv")