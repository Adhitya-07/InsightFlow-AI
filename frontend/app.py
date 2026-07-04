import streamlit as st

st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 InsightFlow AI")
st.subheader("AI-Powered Business Intelligence Platform")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)

question = st.text_input(
    "Ask a business question"
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

if st.button("Analyze"):
    if uploaded_file is None:
        st.warning("Please upload a CSV file.")
    elif question == "":
        st.warning("Please enter a question.")
    else:
        st.info("Analysis will be connected in the next milestone.")