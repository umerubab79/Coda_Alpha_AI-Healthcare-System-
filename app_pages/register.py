import streamlit as st
from utils.auth import register_user


def show_register():

    st.markdown("""
    <div class='form-card'>
        <h2 style='text-align:center;color:#1565c0;'>
            Create Healthcare Account
        </h2>
    </div>
    """, unsafe_allow_html=True)

    full_name = st.text_input("👤 Full Name")

    email = st.text_input("📧 Email").strip()

    password = st.text_input(
        "🔒 Password",
        type="password"
    )

    confirm_password = st.text_input(
        "🔒 Confirm Password",
        type="password"
    )

    if st.button(
        "Create Account",
        use_container_width=True
    ):

        # Name Validation
        if not full_name.strip():
            st.error("Please enter your full name")
            return

        # Simple Email Validation
        if not email:
            st.error("Please enter your email")
            return

        if "@" not in email or "." not in email:
            st.error("Please enter a valid email")
            return

        # Password Validation
        if len(password) < 8:
            st.error(
                "Password must be at least 8 characters"
            )
            return

        # Confirm Password
        if password != confirm_password:
            st.error(
                "Passwords do not match"
            )
            return

        # Register User
        success = register_user(
            full_name,
            email,
            password
        )

        if success:

            st.success(
                "Account Created Successfully ✅"
            )

            st.session_state.page = "login"

            st.rerun()

        else:

            st.error(
                "Email already exists"
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "⬅ Back To Home",
            use_container_width=True
        ):
            st.session_state.page = "home"
            st.rerun()

    with col2:

        if st.button(
            "Already Have Account? Login",
            use_container_width=True
        ):
            st.session_state.page = "login"
            st.rerun()