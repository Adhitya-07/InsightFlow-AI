import sys
from pathlib import Path

# ----------------------------------------------------
# Add Project Root
# ----------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

# ----------------------------------------------------
# Imports
# ----------------------------------------------------
import streamlit as st
import pandas as pd

from business_analyst.analysis import (
    create_business_prompt,
    calculate_kpis
)

from business_analyst.gemini import ask_gemini
from business_analyst.report import generate_report

from business_analyst.visualization import (
    revenue_by_product,
    revenue_by_category,
    revenue_trend,
    units_by_product
)

# ----------------------------------------------------
# Streamlit Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------
# Header
# ----------------------------------------------------
st.title("📊 InsightFlow AI")
st.caption("AI Powered Business Intelligence Platform")

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------
with st.sidebar:

    st.header("📂 Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV Dataset",
        type=["csv"]
    )

    st.divider()

    st.header("💬 AI Assistant")

    question = st.text_area(
        "Ask your business question",
        height=120,
        placeholder="Example:\nWhich product generated the highest revenue?"
    )

    analyze = st.button(
        "🚀 Analyze Dataset",
        use_container_width=True
    )

    st.divider()

    st.header("ℹ About")

    st.write("""
**InsightFlow AI**

Business Intelligence Platform

Built with

- Streamlit
- Google Gemini
- Google ADK
- Pandas
- Plotly
""")

# ----------------------------------------------------
# Main App
# ----------------------------------------------------
if uploaded_file is not None:

    try:

        # ---------------------------------------------
        # Read Dataset
        # ---------------------------------------------
        df = pd.read_csv(uploaded_file)

        st.success("✅ Dataset uploaded successfully!")

        # ---------------------------------------------
        # Calculate KPIs
        # ---------------------------------------------
        kpis = calculate_kpis(df)

        # ---------------------------------------------
        # KPI Dashboard
        # ---------------------------------------------
        st.subheader("📈 Business Dashboard")

        row1_col1, row1_col2, row1_col3, row1_col4 = st.columns(4)

        with row1_col1:
            st.metric(
                "💰 Total Revenue",
                f"{kpis.get('Total Revenue', 0):,}"
            )

        with row1_col2:
            st.metric(
                "📦 Units Sold",
                f"{kpis.get('Total Units Sold', 0):,}"
            )

        with row1_col3:
            st.metric(
                "💵 Average Revenue",
                f"{kpis.get('Average Revenue', 0):,.2f}"
            )

        with row1_col4:
            st.metric(
                "🛍 Products",
                df["Product"].nunique()
                if "Product" in df.columns
                else "-"
            )

        row2_col1, row2_col2, row2_col3 = st.columns(3)

        with row2_col1:
            st.metric(
                "🏆 Top Product",
                kpis.get("Top Product", "-")
            )

        with row2_col2:
            st.metric(
                "🏆 Top Category",
                kpis.get("Top Category", "-")
            )

        with row2_col3:
            st.metric(
                "📄 Records",
                len(df)
            )

        st.divider()

        # ---------------------------------------------
        # Dataset Overview
        # ---------------------------------------------
        st.subheader("📌 Dataset Overview")

        st.info(
            f"""
**Rows:** {len(df)}

**Columns:** {len(df.columns)}

**Missing Values:** {df.isnull().sum().sum()}

**Products:** {df['Product'].nunique() if 'Product' in df.columns else 'N/A'}

**Categories:** {df['Category'].nunique() if 'Category' in df.columns else 'N/A'}
"""
        )

        # ---------------------------------------------
        # Charts
        # ---------------------------------------------
        st.subheader("📊 Business Visualizations")

        tab1, tab2, tab3, tab4 = st.tabs(
            [
                "Revenue",
                "Category",
                "Trend",
                "Units"
            ]
        )
                # ---------------------------------------------
        # Revenue by Product
        # ---------------------------------------------
        with tab1:

            fig = revenue_by_product(df)

            if fig:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
            else:
                st.info("Revenue by Product chart is unavailable for this dataset.")

        # ---------------------------------------------
        # Revenue by Category
        # ---------------------------------------------
        with tab2:

            fig = revenue_by_category(df)

            if fig:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
            else:
                st.info("Revenue by Category chart is unavailable for this dataset.")

        # ---------------------------------------------
        # Revenue Trend
        # ---------------------------------------------
        with tab3:

            fig = revenue_trend(df)

            if fig:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
            else:
                st.info("Revenue Trend chart is unavailable for this dataset.")

        # ---------------------------------------------
        # Units Sold
        # ---------------------------------------------
        with tab4:

            fig = units_by_product(df)

            if fig:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
            else:
                st.info("Units Sold chart is unavailable for this dataset.")

        st.divider()

        # ---------------------------------------------
        # Dataset Preview
        # ---------------------------------------------
        with st.expander(
            "📋 Dataset Preview",
            expanded=False
        ):

            st.dataframe(
                df,
                use_container_width=True
            )

        st.divider()

        # ---------------------------------------------
        # AI Analysis
        # ---------------------------------------------
        if analyze:

            if question.strip() == "":
                st.warning("Please enter a business question.")
                st.stop()

            summary = {
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": list(df.columns),
                "missing_values": df.isnull().sum().to_dict(),
                "data_types": df.dtypes.astype(str).to_dict(),
                "sample_data": df.head(5).to_dict(orient="records")
            }

            with st.spinner("🤖 InsightFlow AI is analyzing your dataset..."):

                prompt = create_business_prompt(
                    summary,
                    question
                )

                insights = ask_gemini(prompt)

            st.divider()

            st.subheader("🧠 Executive Business Analysis")

            st.markdown(insights)

            st.success("✅ Analysis completed successfully!")

            report_path = generate_report(
                summary,
                insights
            )

            with open(report_path, "rb") as report_file:

                st.download_button(
                    label="📄 Download Business Report",
                    data=report_file,
                    file_name="InsightFlow_Business_Report.md",
                    mime="text/markdown",
                    use_container_width=True
                )

    except Exception as e:

        st.error("❌ An unexpected error occurred while processing your dataset.")

        st.exception(e)

else:

    st.info("👈 Upload a CSV dataset from the sidebar to begin your analysis.")
        