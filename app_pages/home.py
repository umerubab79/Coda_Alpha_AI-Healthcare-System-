import streamlit as st

def show_home():

    st.markdown("""
    <div class="hero-card">

    <h1 class="hero-title">
    🏥 AI Healthcare Management System
    </h1>

    <p class="hero-subtitle">
    Multi Disease Prediction Platform Powered by Artificial Intelligence
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Diseases Supported", "3+")

    with col2:
        st.metric("AI Accuracy", "95%")

    with col3:
        st.metric("Medical Reports", "PDF")

    st.write("")
    st.write("")

    c1, c2 = st.columns(2)

    with c1:
        if st.button(
            "🔐 Login",
            use_container_width=True
        ):
            st.session_state.page = "login"
            st.rerun()

    with c2:
        if st.button(
            "📝 Register",
            use_container_width=True
        ):
            st.session_state.page = "register"
            st.rerun()

    st.write("")
    st.info("""
    Features:

    ✔ Multi Disease Prediction

    ✔ AI Healthcare Dashboard

    ✔ Prediction History

    ✔ Medical Reports PDF

    ✔ AI Health Assistant
    """)