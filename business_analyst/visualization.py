import plotly.express as px
import pandas as pd


def revenue_by_product(df: pd.DataFrame):
    """
    Returns a bar chart of revenue grouped by product.
    """

    if "Product" not in df.columns or "Revenue" not in df.columns:
        return None

    revenue = (
        df.groupby("Product")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        revenue,
        x="Product",
        y="Revenue",
        title="Revenue by Product",
        text_auto=True
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Product",
        yaxis_title="Revenue",
        title_x=0.5
    )

    return fig


def revenue_by_category(df: pd.DataFrame):
    """
    Returns a pie chart showing revenue by category.
    """

    if "Category" not in df.columns or "Revenue" not in df.columns:
        return None

    revenue = (
        df.groupby("Category")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        revenue,
        names="Category",
        values="Revenue",
        title="Revenue Distribution by Category",
        hole=0.45
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5
    )

    return fig


def revenue_trend(df: pd.DataFrame):
    """
    Returns a line chart of revenue over time.
    """

    if "Date" not in df.columns or "Revenue" not in df.columns:
        return None

    data = df.copy()

    data["Date"] = pd.to_datetime(data["Date"])

    revenue = (
        data.groupby("Date")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        revenue,
        x="Date",
        y="Revenue",
        markers=True,
        title="Revenue Trend"
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Date",
        yaxis_title="Revenue"
    )

    return fig


def units_by_product(df: pd.DataFrame):
    """
    Returns a bar chart of units sold by product.
    """

    if "Product" not in df.columns or "Units Sold" not in df.columns:
        return None

    units = (
        df.groupby("Product")["Units Sold"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        units,
        x="Product",
        y="Units Sold",
        title="Units Sold by Product",
        text_auto=True
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Product",
        yaxis_title="Units Sold"
    )

    return fig