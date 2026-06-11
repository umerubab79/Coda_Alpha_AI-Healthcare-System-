import streamlit as st

def show_sidebar():

    st.sidebar.title("🏥 Healthcare System")

    if st.session_state.get("logged_in"):

        menu = st.sidebar.radio(
            "Navigation",
            [
                "Dashboard",
                "Disease Prediction",
                "History",
                "Analytics",
                "Profile",
                "Reports",
                "AI Assistant"
            ],
            key="unique_main_sidebar_radio"   # 🔥 FIX HERE
        )

        if st.sidebar.button("🚪 Logout", key="logout_btn"):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.rerun()

        return menu

    else:
        st.sidebar.warning("Please login first")
        return "login"