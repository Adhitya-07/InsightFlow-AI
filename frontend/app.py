import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

import streamlit as st
import pandas as pd

from business_analyst.analysis import (
    create_business_prompt,
    calculate_kpis
)
from business_analyst.dataset_detector import detect_dataset_type
from business_analyst.gemini import ask_gemini
from business_analyst.report import generate_report
from business_analyst.visualization import (
    revenue_by_product,
    revenue_by_category,
    revenue_trend,
    units_by_product,
)

# -------------------------------------------------
# Page Configuration (Must be first Streamlit call)
# -------------------------------------------------

st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------------------------------------
# Load CSS
# -------------------------------------------------

css_path = PROJECT_ROOT / "frontend" / "style.css"

if css_path.exists():
    with open(css_path, encoding="utf-8") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True,
        )

# -------------------------------------------------
# Header
# -------------------------------------------------

st.title("📊 InsightFlow AI")
st.caption("AI Powered Business Intelligence Platform")

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

with st.sidebar:

    st.header("📂 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"],
    )

    st.divider()

    st.header("💬 AI Assistant")

    question = st.text_area(
        "Ask a business question",
        placeholder="Example:\nWhich product generated the highest revenue?",
        height=120,
    )

    analyze = st.button(
        "🚀 Analyze Dataset",
        use_container_width=True,
    )

    st.divider()

    st.header("ℹ About")

    st.write(
        """
InsightFlow AI helps analyze business datasets using Google Gemini.

### Features

- KPI Dashboard
- Interactive Charts
- Executive AI Analysis
- PDF Report Generation
"""
    )

# -------------------------------------------------
# Main Application
# -------------------------------------------------

if uploaded_file is None:

    st.info("👈 Upload a CSV dataset from the sidebar to begin.")

    st.stop()

try:

    df = pd.read_csv(uploaded_file)

except Exception as error:

    st.error("Unable to read the uploaded CSV.")

    st.exception(error)

    st.stop()

st.success("✅ Dataset uploaded successfully!")

dataset_type = detect_dataset_type(df)

summary = {
    "dataset_type": dataset_type,
    "rows": len(df),
    "columns": len(df.columns),
    "column_names": list(df.columns),
    "missing_values": df.isnull().sum().to_dict(),
    "data_types": df.dtypes.astype(str).to_dict(),
}

kpis = calculate_kpis(df)

# -------------------------------------------------
# KPI Dashboard
# -------------------------------------------------

st.header("📊 KPI Dashboard")
# -------------------------------------------------
# KPI Cards
# -------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Revenue",
        f"{kpis.get('Total Revenue', 0):,}",
    )

with col2:
    st.metric(
        "📦 Units Sold",
        f"{kpis.get('Total Units Sold', 0):,}",
    )

with col3:
    st.metric(
        "💵 Average Revenue",
        f"{kpis.get('Average Revenue', 0):,.2f}",
    )

with col4:
    st.metric(
        "🛍 Products",
        df["Product"].nunique()
        if "Product" in df.columns
        else "-",
    )

col5, col6, col7 = st.columns(3)

with col5:
    st.metric(
        "🏆 Top Product",
        kpis.get("Top Product", "-"),
    )

with col6:
    st.metric(
        "🏆 Top Category",
        kpis.get("Top Category", "-"),
    )

with col7:
    st.metric(
        "📄 Records",
        len(df),
    )

# -------------------------------------------------
# Dataset Overview
# -------------------------------------------------

st.divider()

st.header("📋 Dataset Overview")

overview_col1, overview_col2 = st.columns(2)

with overview_col1:

    st.info(
        f"""
**Dataset Type:** {dataset_type}

**Rows:** {len(df)}

**Columns:** {len(df.columns)}

**Missing Values:** {df.isnull().sum().sum()}
"""
    )

with overview_col2:

    st.info(
        f"""
**Products:** {df['Product'].nunique() if 'Product' in df.columns else 'N/A'}

**Categories:** {df['Category'].nunique() if 'Category' in df.columns else 'N/A'}

**Data Types:** {len(df.dtypes.unique())}
"""
    )

# -------------------------------------------------
# Interactive Charts
# -------------------------------------------------

st.divider()

st.header("📈 Interactive Analytics")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Revenue by Product",
        "Revenue by Category",
        "Revenue Trend",
        "Units Sold",
    ]
)

with tab1:

    figure = revenue_by_product(df)

    if figure is not None:
        st.plotly_chart(
            figure,
            use_container_width=True,
        )
    else:
        st.info("Revenue by Product chart is unavailable.")

with tab2:

    figure = revenue_by_category(df)

    if figure is not None:
        st.plotly_chart(
            figure,
            use_container_width=True,
        )
    else:
        st.info("Revenue by Category chart is unavailable.")

with tab3:

    figure = revenue_trend(df)

    if figure is not None:
        st.plotly_chart(
            figure,
            use_container_width=True,
        )
    else:
        st.info("Revenue Trend chart is unavailable.")

with tab4:

    figure = units_by_product(df)

    if figure is not None:
        st.plotly_chart(
            figure,
            use_container_width=True,
        )
    else:
        st.info("Units Sold chart is unavailable.")

# -------------------------------------------------
# Dataset Preview
# -------------------------------------------------

st.divider()

st.header("📄 Dataset Preview")

with st.expander(
    "View Dataset",
    expanded=False,
):

    st.dataframe(
        df,
        use_container_width=True,
    )

st.divider()
# -------------------------------------------------
# AI Analysis
# -------------------------------------------------

st.header("🧠 Executive AI Analysis")

if analyze:

    if not question.strip():

        st.warning("Please enter a business question.")

    else:

        summary["sample_data"] = df.head(5).to_dict(
            orient="records"
        )

        with st.spinner(
            "🤖 InsightFlow AI is analyzing your dataset..."
        ):

            prompt = create_business_prompt(
                summary,
                question,
            )

            insights = ask_gemini(prompt)

        st.success("✅ Analysis completed successfully!")

        st.markdown(insights)

        # -----------------------------------------
        # Generate Report
        # -----------------------------------------

        try:

            report_path = generate_report(
                summary,
                insights,
            )

            st.divider()

            st.header("📄 Export Report")

            with open(report_path, "rb") as file:

                st.download_button(
                    label="📥 Download Business Report",
                    data=file.read(),
                    file_name="InsightFlow_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )

        except Exception as error:

            st.error("Failed to generate the report.")

            st.exception(error)

else:

    st.info(
        "Ask a business question in the sidebar and click "
        "**Analyze Dataset**."
    )
