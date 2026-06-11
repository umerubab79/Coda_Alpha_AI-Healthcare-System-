import streamlit as st
from utils.auth import login_user


def show_login():

    st.markdown("""
    <div class='form-card'>
    <h2 style='text-align:center;color:#1565c0;'>
    Login To Healthcare System
    </h2>
    </div>
    """,
    unsafe_allow_html=True)

    email = st.text_input("📧 Email")

    password = st.text_input(
        "🔒 Password",
        type="password"
    )

    if st.button(
        "Login",
        use_container_width=True
    ):

        user = login_user(
            email,
            password
        )

        if user:

            st.session_state.logged_in = True
            st.session_state.user = user

            st.session_state.page = "dashboard"

            st.rerun()

        else:

            st.error(
                "Invalid Credentials"
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Home"):
            st.session_state.page = "home"
            st.rerun()

    with col2:
        if st.button(
            "Create New Account"
        ):
            st.session_state.page = "register"
            st.rerun()