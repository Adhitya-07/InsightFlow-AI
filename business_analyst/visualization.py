import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


def revenue_by_product(csv_file: str):
    """
    Creates a bar chart showing revenue by product.
    """

    df = pd.read_csv(csv_file)

    revenue = (
        df.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    revenue.plot(kind="bar")

    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")

    output = REPORTS_DIR / "revenue_by_product.png"

    plt.tight_layout()
    plt.savefig(output)
    plt.close()

    return str(output)


def revenue_by_category(csv_file: str):
    """
    Creates a revenue-by-category pie chart.
    """

    df = pd.read_csv(csv_file)

    revenue = df.groupby("Category")["Revenue"].sum()

    plt.figure(figsize=(6, 6))

    revenue.plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.ylabel("")
    plt.title("Revenue by Category")

    output = REPORTS_DIR / "revenue_by_category.png"

    plt.tight_layout()
    plt.savefig(output)
    plt.close()

    return str(output)