import os
from urllib import response
import streamlit as st
# Import Mistral client import Mistral library
from mistralai.client import Mistral
Mistral_API_KEY =st.secrets["MISTRAL"]["api_key"]
if not Mistral_API_KEY:
    st.error("Add your Mistral API")
    st.stop()
client = Mistral(api_key="A0DsvvHnDkAb8crVrcidySCX6web9o9a")
if "history" not in st.session_state:
       st.session_state["history"] = []
       user_input = st.text_input("Ask me anything")
def get_mistral_response(user_message):
    message=[
             {"role": "system", "content": "You are a helpful assistant."},
             {"role": "user","content": user_message}
            
    ],
    response = client.chat.complete(model="mistral-small-latest", messages=messages,response_format={"type": "text"})
    return response
#user input
if user_input:
      st.session_state.history.append({"role": "user", "content": user_input})
      with st.spinner("Generating response..."):
            reply = get_mistral_response(user_input)
            st.session_state.history.append({"role" : "assistant", "content" : reply})
for chat in st.session_state.history:
    if chat["role"] =="user":
          st.markdown(f"**You:** {chat['content']}")
    else:
        st.markdown(f"**AI:** {chat['content']}")

