import os
from http.client import responses

from dotenv import load_dotenv

import streamlit as st
from langchain_groq import ChatGroq


load_dotenv(verbose=True)

#streamLit page setup

st.set_page_config(
    page_title="💭ChatBot",
    page_icon="🤖",
    layout="centered"
)
st.title("💭 Genrative AI chatbot")


#initiate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

#show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#llm inititate

llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    temperature=0.0,
)

user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
    st.chat_message("User").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user" , "content": user_prompt})
    response = llm.invoke(
        input = [{"role":"system" , "content": "You are a helput assistant"}, *st.session_state.chat_history],

    )
    assistant_response  = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)