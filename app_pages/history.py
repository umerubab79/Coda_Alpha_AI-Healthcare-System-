import streamlit as st
import pandas as pd

from utils.prediction_db import (
    get_user_predictions
)


def show_history():

    st.title(
        "📜 Prediction History"
    )

    data = get_user_predictions(
        st.session_state.user[2]
    )

    if not data:

        st.info(
            "No Prediction History Found"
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
        "Search Records"
    )

    keyword = st.text_input(
        "Search Patient"
    )

    if keyword:

        df = df[
            df["Patient"]
            .astype(str)
            .str.contains(
                keyword,
                case=False
            )
        ]

    st.dataframe(
        df,
        use_container_width=True
    )

    csv = df.to_csv(
        index=False
    )

    st.download_button(
        "⬇ Download CSV",
        csv,
        "prediction_history.csv",
        "text/csv"
    )