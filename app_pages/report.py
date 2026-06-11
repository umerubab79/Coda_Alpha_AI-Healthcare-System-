import streamlit as st


def show_reports():

    st.title("📄 Medical Reports")

    st.info(
        "Generated medical reports will appear here."
    )

    st.write(
        "Download patient prediction reports in PDF format."
    )

    st.success(
        "Reports module ready."
    )