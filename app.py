import streamlit as st
from transformers import pipeline
import wikipedia
import math
import speech_recognition as sr

# ------------------ MODEL ------------------
pipe = pipeline("text-generation", model="gpt2", max_new_tokens=100)

# ------------------ TOOLS ------------------
def wiki_tool(query):
    try:
        return wikipedia.summary(query, sentences=2)
    except:
        return "No result found"

def calculator_tool(query):
    try:
        return str(eval(query, {"__builtins__": None}, {"sqrt": math.sqrt}))
    except:
        return None

def chatbot(query):
    if any(op in query for op in ["+", "-", "*", "/", "sqrt"]):
        result = calculator_tool(query)
        if result:
            return "🧮 " + result

    if any(word in query.lower() for word in ["who", "what", "tell", "about"]):
        return "📚 " + wiki_tool(query)

    response = pipe(query)[0]["generated_text"]
    return "🤖 " + response

# ------------------ VOICE INPUT ------------------
def voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎤 Listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        return text
    except:
        return "Sorry, could not understand audio"

# ------------------ UI CONFIG ------------------
st.set_page_config(page_title="AI Chatbot", layout="centered")

# 🌙 Dark theme styling
st.markdown("""
    <style>
    body {background-color: #0E1117; color: white;}
    .stTextInput>div>div>input {
        background-color: #262730;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 AI Chatbot Assistant")
st.write("💬 Chat | 🧮 Calculator | 📚 Wikipedia | 🎤 Voice")

# ------------------ SESSION STATE ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ DISPLAY CHAT ------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ------------------ INPUT ------------------
col1, col2 = st.columns([4,1])

with col1:
    user_input = st.text_input("Type your message")

with col2:
    if st.button("🎤"):
        user_input = voice_input()

# ------------------ PROCESS ------------------
if st.button("Send") and user_input:
    # User message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Bot response
    response = chatbot(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()

# ------------------ FOOTER ------------------
st.write("---")
st.caption("✨ Built with Streamlit | Jayashri 🚀")