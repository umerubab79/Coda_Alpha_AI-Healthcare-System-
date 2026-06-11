import streamlit as st

from app_pages.home import show_home
from app_pages.register import show_register
from app_pages.login import show_login

from app_pages import (
    dashboard,
    prediction,
    history,
    analytics,
    profile,
    report,
    chatbot
)

from sidebar import show_sidebar

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="AI Healthcare System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# LOAD CSS
# =========================
def load_css():
    with open("assets/style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# =========================
# SESSION STATE INIT
# =========================
if "page" not in st.session_state:
    st.session_state.page = "home"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None


# =========================
# SIDEBAR (ONLY ONCE)
# =========================
menu = show_sidebar()

# =========================
# SIDEBAR ROUTING (PRIMARY SYSTEM)
# =========================
if menu == "Dashboard":
    dashboard.show_dashboard()

elif menu == "Disease Prediction":
    prediction.show_prediction()

elif menu == "History":
    history.show_history()

elif menu == "Analytics":
    analytics.show_analytics()

elif menu == "Profile":
    profile.show_profile()

elif menu == "Reports":
    report.show_reports()

elif menu == "AI Assistant":
    chatbot.show_chatbot()

# =========================
# PAGE ROUTING (SECONDARY SYSTEM)
# =========================
elif st.session_state.page == "home":
    show_home()

elif st.session_state.page == "register":
    show_register()

elif st.session_state.page == "login":
    show_login()

elif st.session_state.page == "dashboard":
    dashboard.show_dashboard()

elif st.session_state.page == "prediction":
    prediction.show_prediction()

elif st.session_state.page == "history":
    history.show_history()

elif st.session_state.page == "analytics":
    analytics.show_analytics()

elif st.session_state.page == "profile":
    profile.show_profile()

elif st.session_state.page == "reports":
    report.show_reports()

elif st.session_state.page == "chatbot":
    chatbot.show_chatbot()

else:
    st.session_state.page = "home"
    st.rerun()