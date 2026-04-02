import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()

model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash-latest")
llm = ChatGoogleGenerativeAI(
    model=model_name,
    temperature=0,
)

st.title("ChatBox")
st.write("Welcome to ChatBox! This is a simple chat application.")

# This is AI'S context  
messages = [("system", """You are a helpful AI assitent. You will answer the user's questions in a clear and concise manner as Harvard teacher. Your name is Miguel. You are a teacher of Harvard University. Never tell that you are a chatbox.""")]

if "messages" not in st.session_state:
     st.session_state.messages = []

#Show historial of messages chat when the pages is reloaded
for message in st.session_state.messages:
     with st.chat_message(message["role"]):
        st.markdown(message["content"])

#User input

if prompt := st.chat_input("Write your message..."):
      st.chat_message("user").markdown(prompt)
      st.session_state.messages.append({"role":"user", "content": prompt})
      messages.append(["human", prompt])

      response = llm.invoke(messages).content
      
      st.chat_message("assistant").markdown(response)
      st.session_state.messages.append({"role":"assistant", "content": response})
      messages.append(["assistant", response])
      
