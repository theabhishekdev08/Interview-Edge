import streamlit as st
import ollama

def show_helpbot():

    
    st.markdown("""
    <style>

    .stApp {
        background-color: #0f172a;
    }

    .user-msg {
        background-color: #1e293b;
        padding: 12px 16px;
        border-radius: 12px;
        margin: 8px 0;
        color: #ffffff;
        text-align: right;
    }

    .bot-msg {
        background-color: #111827;
        padding: 12px 16px;
        border-radius: 12px;
        margin: 8px 0;
        color: #e5e7eb;
        text-align: left;
        border: 1px solid #1f2937;
    }

    .title {
        font-size: 28px;
        font-weight: bold;
        color: #00ADB5;
        text-align: center;
        margin-bottom: 20px;
    }

    .stChatInput input {
        border-radius: 20px !important;
        padding: 10px !important;
    }

    </style>
    """, unsafe_allow_html=True)

    
    st.markdown('<div class="title">🤖 Interview Edge AI Assistant</div>', unsafe_allow_html=True)

    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="user-msg">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-msg">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

    
    prompt = st.chat_input("💬 Ask anything about resume, interview Questions, skills...")

    if prompt:
        
        st.session_state.messages.append({"role": "user", "content": prompt})

        
        st.markdown(f'<div class="user-msg">🧑 {prompt}</div>', unsafe_allow_html=True)

        
        bot_placeholder = st.empty()
        full_reply = ""

        stream = ollama.chat(
            model="llama3.2",
            messages=st.session_state.messages,
            stream=True   
        )

        for chunk in stream:
            if "message" in chunk:
                content = chunk["message"]["content"]
                full_reply += content

                
                bot_placeholder.markdown(
                    f'<div class="bot-msg">🤖 {full_reply}▌</div>',
                    unsafe_allow_html=True
                )

        
        bot_placeholder.markdown(
            f'<div class="bot-msg">🤖 {full_reply}</div>',
            unsafe_allow_html=True
        )

        
        st.session_state.messages.append({
            "role": "assistant",
            "content": full_reply
        })