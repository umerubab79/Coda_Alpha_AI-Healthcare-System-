import streamlit as st


def show_chatbot():

    st.title("🤖 AI Health Assistant ")

    # =========================
    # SESSION CHAT HISTORY
    # =========================
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # =========================
    # USER INPUT
    # =========================
    user_input = st.text_input("Type your health problem:")

    if st.button("Send"):

        if user_input.strip():

            response = generate_response(user_input)

            # save chat
            st.session_state.chat_history.append(("You", user_input))
            st.session_state.chat_history.append(("AI", response))

        else:
            st.warning("Please type something.")

    # =========================
    # DISPLAY CHAT HISTORY
    # =========================
    for sender, message in st.session_state.chat_history:
        if sender == "You":
            st.markdown(f"🧑 **You:** {message}")
        else:
            st.markdown(f"🤖 **AI:** {message}")


# =========================
# AI RESPONSE ENGINE
# =========================
def generate_response(text):

    text = text.lower()

    # Fever + Headache
    if "fever" in text and "headache" in text:
        return "Possible: Viral infection or flu. Suggestion: Rest, fluids, paracetamol if needed."

    # Fever only
    elif "fever" in text:
        return "Possible: Infection or viral fever. Suggestion: Stay hydrated and monitor temperature."

    # Headache only
    elif "headache" in text:
        return "Possible: Stress or dehydration. Suggestion: Rest and reduce screen time."

    # Cough
    elif "cough" in text:
        return "Possible: Cold or respiratory infection. Suggestion: Warm fluids and rest."

    # Chest pain
    elif "chest pain" in text:
        return "⚠ Serious symptom detected. Please consult a doctor immediately."

    # Stomach pain
    elif "stomach" in text or "pain" in text:
        return "Possible: Digestive issue. Suggestion: Light food and hydration."

    # Default
    else:
        return "I need more details. Please describe symptoms like fever, pain, cough, etc."