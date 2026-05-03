import streamlit as st

# Page config

st.set_page_config(page_title="MockBot", page_icon="🤖")
st.title("🤖 MockBot")
st.caption("Ai assistant. No LLM or API used.")

# Session state init
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Mock response logic ──────────────────────────────────
def get_response(user_input: str) -> str:
    text = user_input.lower().strip()
    rules = [
        (["hello", "hi", "hey"],
            "Hello! 👋 How can I help you today?"),
        (["python", "programming"],
            "Python is a versatile language used in AI, web dev, and automation."),
        (["streamlit"],
            "Streamlit lets you build data apps in pure Python — no front-end needed!"),
        (["ai", "artificial intelligence"],
            "AI simulates human intelligence in machines using data and algorithms."),
        (["who are you", "what are you"],
            "I'm MockBot — a rule-based assistant  🤖"),
        (["help"],
            "Try asking about: Python, Streamlit, AI, or just say hello!"),
        (["bye", "goodbye"],
            "Goodbye! Have a great day 😊"),
    ]
    for keywords, reply in rules:
        if any(kw in text for kw in keywords):
            return reply
    return f"You said: '{user_input}' — I'm rule-based, so I keep it simple!"

#  Sidebar 

with st.sidebar:
    st.header("About")
    st.info("A simple Ai Chatbot without LLM or API.")
    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = []
       

#  Render history 

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

#Inputs
if prompt := st.chat_input("Type a message…"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    reply = get_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)