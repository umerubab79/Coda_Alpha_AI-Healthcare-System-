import streamlit as st
import pandas as pd
import plotly.express as px

from utils.prediction_db import (
    get_user_predictions
)


def show_analytics():

    st.title(
        "📊 Healthcare Analytics"
    )

    data = get_user_predictions(
        st.session_state.user[2]
    )

    if not data:

        st.info(
            "No Analytics Data"
        )
        return

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Email",
            "Patient",
            "Age",
            "Disease",
            "Result",
            "Confidence",
            "Risk",
            "Date"
        ]
    )

    st.subheader(
        "Disease Distribution"
    )

    fig1 = px.pie(
        df,
        names="Disease",
        title="Disease Analysis"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.subheader(
        "Risk Analysis"
    )

    fig2 = px.bar(
        df,
        x="Risk",
        color="Risk"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.metric(
        "Average Confidence",
        f"{round(df['Confidence'].mean(),2)}%"
    )