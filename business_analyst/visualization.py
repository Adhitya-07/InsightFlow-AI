import pandas as pd
import plotly.express as px


def revenue_by_product(df: pd.DataFrame):
    """Bar chart of revenue by product."""

    required_columns = {"Product", "Revenue"}

    if not required_columns.issubset(df.columns):
        return None

    revenue = (
        df.groupby("Product", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
    )

    fig = px.bar(
        revenue,
        x="Product",
        y="Revenue",
        title="Revenue by Product",
        text_auto=True,
    )

    fig.update_layout(
        xaxis_title="Product",
        yaxis_title="Revenue",
        template="plotly_white"
    )

    return fig


def revenue_by_category(df: pd.DataFrame):
    """Pie chart of revenue by category."""

    required_columns = {"Category", "Revenue"}

    if not required_columns.issubset(df.columns):
        return None

    revenue = (
        df.groupby("Category", as_index=False)["Revenue"]
        .sum()
    )

    fig = px.pie(
        revenue,
        names="Category",
        values="Revenue",
        title="Revenue by Category",
        hole=0.4
    )

    return fig


def revenue_trend(df: pd.DataFrame):
    """Line chart of revenue over time."""

    required_columns = {"Date", "Revenue"}

    if not required_columns.issubset(df.columns):
        return None

    temp = df.copy()

    temp["Date"] = pd.to_datetime(
        temp["Date"],
        errors="coerce"
    )

    temp = temp.dropna(subset=["Date"])

    if temp.empty:
        return None

    revenue = (
        temp.groupby("Date", as_index=False)["Revenue"]
        .sum()
    )

    fig = px.line(
        revenue,
        x="Date",
        y="Revenue",
        title="Revenue Trend",
        markers=True
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Revenue",
        template="plotly_white"
    )

    return fig


def units_by_product(df: pd.DataFrame):
    """Bar chart of units sold by product."""

    required_columns = {"Product", "Units Sold"}

    if not required_columns.issubset(df.columns):
        return None

    units = (
        df.groupby("Product", as_index=False)["Units Sold"]
        .sum()
        .sort_values("Units Sold", ascending=False)
    )

    fig = px.bar(
        units,
        x="Product",
        y="Units Sold",
        title="Units Sold by Product",
        text_auto=True
    )

    fig.update_layout(
        xaxis_title="Product",
        yaxis_title="Units Sold",
        template="plotly_white"
    )

    return fig