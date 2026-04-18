import streamlit as st
from langgraph_backend_groq import chatbot
from langchain_core.messages import HumanMessage
import uuid
import re

st.set_page_config(
    page_title="English Learning Bot",
    page_icon=":books:",
    layout="centered"
)

st.markdown("# English Learning Bot")


def format_reply_with_name_once(user_name: str, ai_message: str) -> str:
    if not user_name:
        return ai_message

    clean = ai_message.lstrip()
    # Remove repeated leading greetings/name chunks so we add the name only once.
    leading_patterns = [
        rf"^(hello|hi|hey)\s+(again\s*,?\s*)?{re.escape(user_name)}[,\s:!-]*",
        rf"^{re.escape(user_name)}[,\s:!-]*",
        rf"^(hello|hi|hey)\s+(again\s*,?\s*)?[,\s:!-]*",
    ]

    stripped = True
    while stripped and clean:
        stripped = False
        for pattern in leading_patterns:
            updated = re.sub(pattern, "", clean, flags=re.IGNORECASE).lstrip()
            if updated != clean:
                clean = updated
                stripped = True

    # Enforce: user's name appears only once (as prefix).
    clean = re.sub(rf"\b{re.escape(user_name)}\b", "", clean, flags=re.IGNORECASE)
    clean = re.sub(r"\s+", " ", clean).strip(" ,:!-")

    return f"{user_name}, {clean}" if clean else f"{user_name},"

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []
    st.session_state['user_name'] = ''
    st.session_state['stage'] = 'greeting'
    st.session_state['thread_id'] = f"english-learning-{uuid.uuid4()}"

    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': "Hello! I am your English Learning Bot. What is your name?"
    })

for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

user_input = st.chat_input("Type here...")

if user_input:
    st.session_state['message_history'].append({
        'role': 'user',
        'content': user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    if st.session_state['stage'] == 'greeting':
        st.session_state['user_name'] = user_input.strip()
        st.session_state['stage'] = 'chatting'

        chatbot.invoke(
            {
                "messages": [
                    HumanMessage(
                        content=f"My name is {st.session_state['user_name']}. Please remember it for this chat."
                    )
                ]
            },
            config={'configurable': {'thread_id': st.session_state['thread_id']}}
        )

        ai_message = (
            f"Hi {st.session_state['user_name']}! Nice to meet you. "
            "Ask me anything and I will help you practice English."
        )
    else:
        normalized_input = user_input.strip().lower()
        user_name = st.session_state.get('user_name', '').strip()

        if user_name and (
            "what is my name" in normalized_input
            or "tell me my name" in normalized_input
            or "who am i" in normalized_input
            or "do you know my name" in normalized_input
        ):
            ai_message = f"{user_name}, that's your name."
        else:
            response = chatbot.invoke(
                {"messages": [HumanMessage(content=user_input)]},
                config={'configurable': {'thread_id': st.session_state['thread_id']}}
            )

            ai_message = response['messages'][-1].content
            

    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': ai_message
    })

    with st.chat_message("assistant"):
        st.markdown(ai_message)
