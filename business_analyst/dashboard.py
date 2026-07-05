import pandas as pd


def generate_dashboard(df: pd.DataFrame, dataset_type: str):

    dashboard = {}

    if dataset_type == "Sales":

        dashboard["Total Records"] = len(df)

        if "Revenue" in df.columns:
            dashboard["Total Revenue"] = df["Revenue"].sum()
            dashboard["Average Revenue"] = round(df["Revenue"].mean(), 2)

        if "Units Sold" in df.columns:
            dashboard["Units Sold"] = df["Units Sold"].sum()

        if "Product" in df.columns:
            dashboard["Products"] = df["Product"].nunique()

    elif dataset_type == "HR":

        dashboard["Employees"] = len(df)

        if "Department" in df.columns:
            dashboard["Departments"] = df["Department"].nunique()

        if "Salary" in df.columns:
            dashboard["Average Salary"] = round(df["Salary"].mean(), 2)

    elif dataset_type == "Finance":

        dashboard["Rows"] = len(df)

        if "Profit" in df.columns:
            dashboard["Total Profit"] = df["Profit"].sum()

        if "Expense" in df.columns:
            dashboard["Total Expense"] = df["Expense"].sum()

    else:

        dashboard["Rows"] = len(df)
        dashboard["Columns"] = len(df.columns)
        dashboard["Missing Values"] = df.isnull().sum().sum()

    return dashboard