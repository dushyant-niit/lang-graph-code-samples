import streamlit as st
from chatbot_backend_12 import chatbot
from langchain_core.messages import HumanMessage

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# Display history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input('Type here')

if user_input:

    # Store user message
    st.session_state['message_history'].append({
        'role': 'user',
        'content': user_input
    })

    with st.chat_message('user'):
        st.text(user_input)

    # Get AI response
    response = chatbot.invoke(
        {'messages': [HumanMessage(content=user_input)]},
        config=CONFIG
    )

    ai_message = response['messages'][-1].content

    # ✅ Store AI response (correct)
    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': ai_message
    })

    # ✅ Display AI response (correct role)
    with st.chat_message('assistant'):
        st.text(ai_message)