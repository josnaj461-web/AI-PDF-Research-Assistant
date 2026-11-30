import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from pdf_reader import extract_text_from_pdf

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI PDF Research Assistant",
    page_icon="📚",
    layout="wide"
)

# --------------------------------
# LOAD API KEY
# --------------------------------

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# --------------------------------
# CUSTOM CSS DESIGN
# --------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080D1C, #15152F, #101C35);
    color: #F8FAFC;
}
.block-container { max-width: 1150px; padding-top: 2.5rem; padding-bottom: 3rem; }
h1 { color: #C4B5FD; font-weight: 800 !important; }
h2, h3 { color: #C4B5FD !important; }
p, label, .stMarkdown { color: #E2E8F0; }

.hero {
    background: linear-gradient(135deg, #211A45, #172B50);
    border: 1px solid #51417D; border-radius: 22px;
    padding: 45px 25px; text-align: center; margin-bottom: 30px;
    box-shadow: 0 0 40px rgba(124,58,237,0.15);
}
.hero-tag { color: #A78BFA; font-size: 13px; font-weight: bold; letter-spacing: 3px; }
.hero-title {
    font-size: 42px; font-weight: 800;
    background: linear-gradient(90deg, #A78BFA, #60A5FA, #22D3EE);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 20px 0;
}
.hero-description { font-size: 17px; color: #CBD5E1; line-height: 1.7; }

.feature-card {
    background: linear-gradient(145deg, #211A45, #172B50);
    border: 1px solid #51417D; border-radius: 17px;
    padding: 25px 20px; min-height: 190px; transition: 0.3s ease; margin-bottom: 25px;
}
.feature-card:hover {
    border-color: #A78BFA; box-shadow: 0 0 20px rgba(139,92,246,0.2); transform: translateY(-4px);
}
.feature-icon { font-size: 32px; margin-bottom: 12px; }
.feature-title { color: #C4B5FD; font-size: 18px; font-weight: bold; margin-bottom: 10px; }
.feature-description { color: #CBD5E1; font-size: 14px; line-height: 1.6; }

.chat-message { padding: 15px 20px; border-radius: 14px; margin-bottom: 12px; line-height: 1.6; }
.chat-user {
    background: rgba(124,58,237,0.12);
    border: 1px solid rgba(124,58,237,0.3);
    border-left: 4px solid #7C3AED;
}
.chat-ai {
    background: rgba(37,99,235,0.10);
    border: 1px solid rgba(37,99,235,0.25);
    border-left: 4px solid #2563EB;
}
.chat-label { font-size: 12px; font-weight: bold; letter-spacing: 1px; margin-bottom: 8px; opacity: 0.85; }
.chat-user .chat-label { color: #A78BFA; }
.chat-ai  .chat-label { color: #60A5FA; }

[data-testid="stFileUploader"] {
    background: rgba(139,92,246,0.10); border: 1px solid #51417D;
    border-radius: 16px; padding: 20px;
}
.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white; border: none; border-radius: 10px;
    padding: 10px 22px; font-weight: bold; transition: 0.3s ease;
}
.stButton > button:hover {
    background: linear-gradient(90deg, #9333EA, #0891B2);
    color: white; border: none; transform: translateY(-2px);
}
.stTextArea textarea { background: #1E293B; color: white; border: 1px solid #475569; border-radius: 10px; }
.stTextInput input { background: #1E293B; color: white; border: 1px solid #475569; border-radius: 10px; }
.stTabs [data-baseweb="tab"] { color: #CBD5E1; font-weight: 600; }
.stTabs [aria-selected="true"] { color: #A78BFA !important; }
[data-testid="stAlert"] { border-radius: 12px; }
hr { border-color: #334155; }
[data-testid="stSidebar"] { background: #111827; }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# HERO SECTION
# --------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-tag">✦ AI POWERED DOCUMENT INTELLIGENCE</div>
    <div class="hero-title">📚 AI PDF Research Assistant</div>
    <div class="hero-description">
        Your intelligent document companion.<br>
        Upload PDFs, explore information, ask questions
        and generate meaningful summaries with Google Gemini AI.
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# FEATURE CARDS
# --------------------------------

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""<div class="feature-card">
        <div class="feature-icon">📄</div>
        <div class="feature-title">Smart PDF Analysis</div>
        <div class="feature-description">Extract and understand PDF content with advanced text processing.</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""<div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">AI-Powered Answers</div>
        <div class="feature-description">Ask questions and get intelligent answers with full conversation memory.</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""<div class="feature-card">
        <div class="feature-icon">✨</div>
        <div class="feature-title">Instant Summaries</div>
        <div class="feature-description">Generate structured summaries with key points and conclusions.</div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")

# --------------------------------
# API KEY CHECK
# --------------------------------

if not api_key:
    st.error("🔑 Gemini API key not found. Please check your .env file.")
    st.stop()

# --------------------------------
# GEMINI CLIENT (shared, created once)
# --------------------------------

@st.cache_resource
def get_gemini_client():
    return genai.Client(api_key=api_key)

client = get_gemini_client()
MODEL = "gemini-2.0-flash-lite"

# --------------------------------
# SESSION STATE
# --------------------------------

defaults = {"pdf_text": "", "pdf_name": "", "chat_history": [], "summary": ""}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# --------------------------------
# PDF UPLOAD SECTION
# --------------------------------

st.subheader("📂 Upload Your Document")
st.write("Upload a PDF document to begin exploring its contents with AI.")

uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded_file is not None:

    # File size check — warn if large, block if > 50 MB
    file_size_mb = uploaded_file.size / (1024 * 1024)
    if file_size_mb > 50:
        st.error(f"⚠️ File too large ({file_size_mb:.1f} MB). Please upload a PDF under 50 MB for best performance.")
        st.stop()
    elif file_size_mb > 20:
        st.warning(f"📦 Large file detected ({file_size_mb:.1f} MB). Processing may take a moment...")

    if uploaded_file.name != st.session_state.pdf_name:
        with st.spinner("Reading and processing your PDF..."):
            try:
                uploaded_file.seek(0)
                text = extract_text_from_pdf(uploaded_file)
                st.session_state.pdf_text = text
                st.session_state.pdf_name = uploaded_file.name
                st.session_state.chat_history = []
                st.session_state.summary = ""
            except Exception as e:
                st.error(f"Could not read PDF: {e}")
                st.session_state.pdf_text = ""
                st.session_state.pdf_name = ""

    if st.session_state.pdf_text:

        col_info, col_clear = st.columns([4, 1])
        with col_info:
            st.success(f"✅  Loaded: **{st.session_state.pdf_name}**")
            st.caption(f"📊 {len(st.session_state.pdf_text):,} characters processed")
        with col_clear:
            if st.button("🗑️ Clear Chat"):
                st.session_state.chat_history = []
                st.session_state.summary = ""
                st.rerun()

        if len(st.session_state.pdf_text) >= 50000:
            st.info("ℹ️ Large document — only the first 50,000 characters are processed.")

        st.markdown("---")

        # --------------------------------
        # TABS
        # --------------------------------

        tab1, tab2 = st.tabs(["💬 Ask Questions", "✨ Summarize PDF"])

        # =====================
        # TAB 1 - ASK QUESTIONS
        # =====================

        with tab1:
            st.subheader("Ask Your Document")
            st.write("Ask anything — Gemini answers using only your PDF content.")

            if st.session_state.chat_history:
                st.markdown("#### 🗂️ Conversation")
                for entry in st.session_state.chat_history:
                    q = entry["question"].replace("<", "&lt;").replace(">", "&gt;")
                    a = entry["answer"].replace("<", "&lt;").replace(">", "&gt;")
                    st.markdown(f"""<div class="chat-message chat-user">
    <div class="chat-label">🙋 YOU</div>{q}</div>""", unsafe_allow_html=True)
                    st.markdown(f"""<div class="chat-message chat-ai">
    <div class="chat-label">🤖 GEMINI</div>{a}</div>""", unsafe_allow_html=True)

                chat_export = "\n\n".join([
                    f"Q: {e['question']}\n\nA: {e['answer']}"
                    for e in st.session_state.chat_history
                ])
                st.download_button(
                    label="⬇️ Download Chat History",
                    data=chat_export,
                    file_name=f"chat_{st.session_state.pdf_name}.txt",
                    mime="text/plain"
                )
                st.markdown("---")

            question = st.text_area(
                "What would you like to know about this PDF?",
                placeholder="e.g. What are the key findings? Who are the main authors?",
                height=110
            )

            if st.button("🤖 Get AI Answer", use_container_width=True):
                if question.strip():
                    history_context = ""
                    if st.session_state.chat_history:
                        recent = st.session_state.chat_history[-3:]
                        history_context = "PREVIOUS CONVERSATION:\n"
                        for e in recent:
                            history_context += f"Q: {e['question']}\nA: {e['answer']}\n\n"

                    prompt = f"""You are an AI PDF research assistant.

Answer the user question using ONLY the information in the PDF below.
If the answer is not found in the PDF, clearly say so.
Be concise but thorough. Use bullet points when listing multiple items.

{history_context}
PDF CONTENT:
{st.session_state.pdf_text}

USER QUESTION:
{question}
"""
                    with st.spinner("Gemini is thinking..."):
                        try:
                            response = client.models.generate_content(model=MODEL, contents=prompt)
                            st.session_state.chat_history.append({
                                "question": question,
                                "answer": response.text
                            })
                            st.rerun()
                        except Exception as e:
                            st.error(f"AI error: {e}")
                else:
                    st.warning("⚠️ Please enter a question first.")

        # ====================
        # TAB 2 - SUMMARIZE
        # ====================

        with tab2:
            st.subheader("Generate Document Summary")
            st.write("Let Gemini identify the main ideas and key points of your document.")

            if st.session_state.summary:
                st.markdown("#### 📋 Summary")
                st.write(st.session_state.summary)
                st.download_button(
                    label="⬇️ Download Summary",
                    data=st.session_state.summary,
                    file_name=f"summary_{st.session_state.pdf_name}.txt",
                    mime="text/plain"
                )
                if st.button("🔄 Regenerate Summary"):
                    st.session_state.summary = ""
                    st.rerun()
            else:
                if st.button("✨ Generate AI Summary", use_container_width=True):
                    prompt = f"""Summarize the following PDF content clearly and concisely.

Structure your response with these four sections:
1. 📌 Main Topic — What is this document about?
2. 🔑 Key Points — The most important points (use bullet points)
3. 💡 Key Concepts — Important terms or ideas introduced
4. 📝 Conclusion — Main takeaways from the document

PDF CONTENT:
{st.session_state.pdf_text}
"""
                    with st.spinner("Generating your summary..."):
                        try:
                            response = client.models.generate_content(model=MODEL, contents=prompt)
                            st.session_state.summary = response.text
                            st.rerun()
                        except Exception as e:
                            st.error(f"AI error: {e}")

    elif st.session_state.pdf_name == uploaded_file.name:
        st.warning("⚠️ No readable text found in this PDF. It may be scanned or image-based.")

else:
    st.info("📎 Please upload a PDF document to get started.")
