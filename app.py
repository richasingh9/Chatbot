import streamlit as st
from openai import OpenAI

st.title("💬 My First Chatbot")

client = OpenAI(api_key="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
                ")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("You:")

if user_input:
    st.session_state.chat.append(("You", user_input))

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":user_input}]
    )

    bot_reply = response.choices[0].message.content
    st.session_state.chat.append(("Bot", bot_reply))

for speaker, msg in st.session_state.chat:
    st.write(f"**{speaker}:** {msg}")
