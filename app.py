import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Hyderabad ChatGPT PRO", page_icon="🔥")

st.markdown("<h1 style='text-align:center;'>🔥 Hyderabad ChatGPT <span style='color:#FF4B4B;'>PRO</span></h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Hyderabad's Own AI - Fast, Smart & Powerful</p>", unsafe_allow_html=True)

# Get API Key from Secrets only, never hardcode it
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    api_key = st.sidebar.text_input("Enter API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)
    # NEW MODEL - Gemini Helium (Latest Dec 2026)
    model = genai.GenerativeModel("gemini-helium")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sidebar - PRO Menu
    with st.sidebar:
        st.header("⚙️ PRO Menu")
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()
        
        if st.session_state.messages:
            chat_text = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages])
            st.download_button("⬇️ Download Chat", chat_text, file_name="hyderabad-chatgpt-pro.txt")
        
        st.divider()
        st.write("Made in **Hyderabad Made by MOHAMMED IMRAN** ❤️")
        st.write("B.Tech AIML | hafeezpet")

    # Suggestion Buttons
    col1, col2, col3 = st.columns(3)
    prompt = None
    if col1.button("😂 Tell a Joke"):
        prompt = "Tell me a funny joke in English"
    if col2.button("📚 Study Help"):
        prompt = "Give me a 30-day study plan to learn AIML from zero"
    if col3.button("💡 Business Idea"):
        prompt = "Suggest a low-cost business idea to start in Hyderabad"

    # Show Old Chat
    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    # New Question
    user_input = st.chat_input("Ask anything...")
    if user_input:
        prompt = user_input

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = model.generate_content(prompt)
                st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
        st.rerun()
else:
    st.warning("Please add API Key in Secrets first!")
