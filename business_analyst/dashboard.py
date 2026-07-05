import pandas as pd


def generate_dashboard(df: pd.DataFrame, dataset_type: str) -> dict:
    """
    Generate dashboard KPIs based on the detected dataset type.
    """

    dashboard = {}

    if dataset_type == "Sales":

        dashboard["Total Records"] = len(df)

        if "Revenue" in df.columns:
            dashboard["Total Revenue"] = int(df["Revenue"].sum())
            dashboard["Average Revenue"] = round(df["Revenue"].mean(), 2)

        if "Units Sold" in df.columns:
            dashboard["Units Sold"] = int(df["Units Sold"].sum())

        if "Product" in df.columns:
            dashboard["Products"] = df["Product"].nunique()

        if {"Product", "Revenue"}.issubset(df.columns):
            revenue = df.groupby("Product")["Revenue"].sum()
            if not revenue.empty:
                dashboard["Top Product"] = revenue.idxmax()

        if {"Category", "Revenue"}.issubset(df.columns):
            category = df.groupby("Category")["Revenue"].sum()
            if not category.empty:
                dashboard["Top Category"] = category.idxmax()

    elif dataset_type == "HR":

        dashboard["Employees"] = len(df)

        if "Department" in df.columns:
            dashboard["Departments"] = df["Department"].nunique()

        if "Salary" in df.columns:
            dashboard["Average Salary"] = round(df["Salary"].mean(), 2)

        if "Experience" in df.columns:
            dashboard["Average Experience"] = round(df["Experience"].mean(), 1)

    elif dataset_type == "Finance":

        dashboard["Records"] = len(df)

        if "Profit" in df.columns:
            dashboard["Total Profit"] = int(df["Profit"].sum())

        if "Expense" in df.columns:
            dashboard["Total Expense"] = int(df["Expense"].sum())

        if "Income" in df.columns:
            dashboard["Total Income"] = int(df["Income"].sum())

    elif dataset_type == "Marketing":

        dashboard["Campaigns"] = len(df)

        if "Clicks" in df.columns:
            dashboard["Total Clicks"] = int(df["Clicks"].sum())

        if "Impressions" in df.columns:
            dashboard["Total Impressions"] = int(df["Impressions"].sum())

        if "CTR" in df.columns:
            dashboard["Average CTR"] = round(df["CTR"].mean(), 2)

    elif dataset_type == "Inventory":

        dashboard["Items"] = len(df)

        if "Quantity" in df.columns:
            dashboard["Total Quantity"] = int(df["Quantity"].sum())

        if "Stock" in df.columns:
            dashboard["Total Stock"] = int(df["Stock"].sum())

    else:

        dashboard["Rows"] = len(df)
        dashboard["Columns"] = len(df.columns)
        dashboard["Missing Values"] = int(df.isnull().sum().sum())

    return dashboard