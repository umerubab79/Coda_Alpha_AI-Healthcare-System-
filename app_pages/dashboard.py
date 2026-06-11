import streamlit as st
import pandas as pd
from utils.prediction_db import get_user_predictions


def show_dashboard():

    # =========================
    # LOGIN CHECK
    # =========================
    if not st.session_state.get("logged_in"):
        st.error("Please login first.")
        st.session_state.page = "login"
        st.stop()

    if st.session_state.get("user") is None:
        st.error("User session not found.")
        st.session_state.page = "login"
        st.stop()

    # =========================
    # DATA
    # =========================
    try:
        predictions = get_user_predictions(st.session_state.user[2])
    except:
        predictions = []

    total_predictions = len(predictions)

    # =========================
    # DASHBOARD ONLY (NO SIDEBAR HERE)
    # =========================

    st.title("🏥 AI Healthcare Dashboard")

    st.write(f"Welcome back, {st.session_state.user[1]}")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Predictions", total_predictions)

    with col2:
        st.metric("Reports", total_predictions)

    with col3:
        st.metric("Diseases", 3)

    with col4:
        st.metric("Status", "Active")

    st.divider()

    st.subheader("Recent Predictions")

    if predictions:
        df = pd.DataFrame(predictions)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No predictions made yet.")