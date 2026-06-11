import streamlit as st

def show_profile():

    st.title(
        "👤 Profile"
    )

    user = st.session_state.user

    st.markdown(
        f"""
        ### User Information

        Name: {user[1]}

        Email: {user[2]}
        """
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload Profile Picture",
        type=[
            "png",
            "jpg",
            "jpeg"
        ]
    )

    if uploaded_file:

        st.image(
            uploaded_file,
            width=200
        )

    st.success(
        "Account Active"
    )