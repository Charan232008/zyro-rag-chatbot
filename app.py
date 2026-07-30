import streamlit as st
from rag import ask_hr
import os

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Zyro Dynamics HR Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Session State
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Custom Theme
# -----------------------------

st.markdown("""
<style>

.stApp{
    background:#f6f8fb;
    color:#111827;
}

h1,h2,h3,h4,h5,h6,p,label,span{
    color:#111827 !important;
}

[data-testid="stSidebar"]{
    background:white;
    border-right:1px solid #e5e7eb;
}

[data-testid="stSidebar"] *{
    color:#111827 !important;
}

div[data-testid="metric-container"]{
    background:white;
    border:1px solid #e5e7eb;
    border-radius:16px;
    padding:15px;
    box-shadow:0 2px 8px rgba(0,0,0,.05);
}

.stChatMessage{
    background:white;
    border-radius:15px;
    padding:12px;
    border:1px solid #e5e7eb;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.title("🤖 Zyro AI")

    st.subheader("Quick Questions")

    if st.button("Office Timings"):
        st.session_state.ask = "What are the office timings?"

    if st.button("Casual Leaves"):
        st.session_state.ask = "How many casual leaves do employees get?"

    if st.button("Work From Home"):
        st.session_state.ask = "Can employees work from home?"

    st.divider()

    st.metric("PDF Documents", 11)
    st.metric("Knowledge Chunks", 168)
    st.metric("AI Model", "Llama 3.1")

# ==========================================
# HERO SECTION
# ==========================================

st.markdown(
"""
# 🤖 Zyro Dynamics HR Assistant
### Enterprise AI Help Desk
Search HR policies instantly using Retrieval-Augmented Generation (RAG).
"""
)

st.write("")


# ==========================================
# DASHBOARD CARDS
# ==========================================

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric("PDF Documents","11")

with col2:
    st.metric("Knowledge Chunks","168")

with col3:
    st.metric("AI Model","Llama 3.1")

with col4:
    st.metric("Embeddings","MiniLM")
with col2:

    st.markdown(
    """
<div class="metric-box">

<div class="metric-value">168</div>

<div class="metric-title">Knowledge Chunks</div>

</div>
""",
unsafe_allow_html=True
)

with col3:

    st.markdown(
    """
<div class="metric-box">

<div class="metric-value">Llama 3.1</div>

<div class="metric-title">AI Model</div>

</div>
""",
unsafe_allow_html=True
)

with col4:

    st.markdown(
    """
<div class="metric-box">

<div class="metric-value">MiniLM</div>

<div class="metric-title">Embeddings</div>

</div>
""",
unsafe_allow_html=True
)

st.write("")

# ==========================================
# WELCOME MESSAGE
# ==========================================

if len(st.session_state.messages) == 0:

    st.info("""
👋 Welcome to Zyro AI HR Assistant

Ask anything about:

• Office Timings

• Casual Leaves

• Work From Home

• Notice Period

• Probation
""")
# ==========================================
# DISPLAY OLD CHAT
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# HANDLE QUICK QUESTIONS
# ==========================================

if "ask" in st.session_state:

    question = st.session_state.ask

    del st.session_state.ask

else:

    question = st.chat_input("💬 Ask your HR question...")


# ==========================================
# PROCESS QUESTION
# ==========================================

if question:

    # Show user message

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    # Assistant

    with st.chat_message("assistant"):

     with st.spinner("🤖 Zyro AI is analyzing HR policies..."):

        answer, docs = ask_hr(question)

    st.success("✅ Answer Generated Successfully")

    st.markdown(answer)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("📋 Copy Answer", disabled=True)

    with col2:
        st.button("👍 Helpful", disabled=True)

    with col3:
        st.button("👎 Not Helpful", disabled=True)

    st.markdown("---")

    st.subheader("📚 Knowledge Sources")

    for doc in docs:

        filename = os.path.basename(doc.metadata["source"])
        page = doc.metadata.get("page", 0) + 1

        st.info(f"📄 **{filename}**  |  **Page {page}**")

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )

    st.rerun()

    st.divider()

st.caption(
    "Powered by Groq • LangChain • HuggingFace • FAISS • Streamlit"
)