import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cybersecurity Log Analyzer",
    page_icon="🔐"
)

st.title("🔐 Cybersecurity Log Analyzer")
st.write("Monitor and analyze login activities.")

uploaded_file = st.file_uploader(
    "Upload Login Log CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Login Activity")
    st.dataframe(df)

    if "status" in df.columns:
        failed = df[
            df["status"].astype(str).str.lower() == "failed"
        ]

        st.subheader("Failed Login Attempts")
        st.dataframe(failed)

        st.metric("Failed Logins", len(failed))

        if len(failed) >= 5:
            st.warning("Multiple failed login attempts detected!")
        else:
            st.success("No high number of failed logins detected.")
else:
    st.info("Please upload a CSV file to begin analysis.")
