import streamlit as st
import requests



st.title("🤝 Your Personal Assistant")


st.subheader("What can your personal assistant do?")


st.markdown("""
            1. Answer questions on various topics.   
            2. Arrange Calendar events and meetings.  
            3. Read your emails and send replies, can even summarize them for you.
            4. Manage your tasks and to-do lists.
            5. Take quick notes for you.
            6. Track your expenses and budgeting.
            """)


st.subheader("💬 Chat with your assistant")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


user_message = st.chat_input()

      

if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})

    try:
        response = requests.post(
            "http://localhost:5678/webhook/709fa388-1767-4327-8e34-5a0abc0cd274",
            json={"message": user_message},
            timeout=30,
        )
        response.raise_for_status()
        response_data = response.json()

        if isinstance(response_data, list):
            response_data = response_data[0] if response_data else {}
        if not isinstance(response_data, dict) or "output" not in response_data:
            raise ValueError("The webhook response does not contain an 'output' field.")

        ai_response = response_data["output"]
    except (requests.RequestException, ValueError) as error:
        st.error(f"Could not get a response from the assistant: {error}")
    else:
        with st.chat_message("assistant"):
            st.markdown(ai_response)
        st.session_state.messages.append({"role": "assistant", "content": ai_response})