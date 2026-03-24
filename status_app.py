import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(
    page_title="AI Meeting Summary Tool",
    page_icon="📚",
    layout="wide",
)

# ---------- STYLING (MATCHES DOC APP) ----------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #0b1220 0%, #0f172a 100%);
    }

    .block-container {
        max-width: 1120px;
        padding-top: 1.1rem;
        padding-bottom: 1rem;
    }

    h1, h2, h3 {
        letter-spacing: -0.02em;
    }

    .top-note {
        color: #94a3b8;
        margin-bottom: 1rem;
        max-width: 920px;
        line-height: 1.5;
        font-size: 0.98rem;
    }

    .answer-card {
        border: 1px solid #ffffff;
        padding: 14px;
        border-radius: 8px;
        background: #0f172a;
        line-height: 1.55;
        white-space: pre-wrap;
    }

    .empty-state {
        border: 1px dashed #ffffff;
        padding: 14px;
        border-radius: 8px;
        color: #94a3b8;
    }

    div[data-testid="stButton"] > button,
    div[data-testid="stFormSubmitButton"] > button {
        border-radius: 8px;
    }

    div[data-testid="stVerticalBlock"] > div:empty {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- HEADER ----------
st.title("AI Meeting Summary Tool")
st.caption("AI Demo | Built by Aaron Clough")

st.markdown(
    """
    <div class="top-note">
    Paste meeting transcripts, project notes, or weekly updates and generate a structured, executive-ready summary with key points, risks, and action items.
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- SESSION STATE ----------
if "meeting_summary_output" not in st.session_state:
    st.session_state["meeting_summary_output"] = ""

# ---------- TOP ----------
col1, col2 = st.columns(2, gap="large")

# ---------- INPUT ----------
with col1:
    st.subheader("Meeting input")

    with st.expander("ℹ️ What kind of input works best?"):
        st.markdown("""
        This tool works best with:

        - **Meeting transcripts**
        - **Freeform weekly updates**
        - **Structured PM notes**

        **Best results include:**
        - Completed work
        - In progress items
        - Risks or blockers
        - Next steps / action items
        """)

    transcript = st.text_area(
        "Paste meeting transcript or project notes",
        placeholder=(
            "Paste a transcript or project update...\n\n"
            "Example:\n"
            "- Completed:\n"
            "- In progress:\n"
            "- Risks:\n"
            "- Next steps:"
        ),
        label_visibility="collapsed",
    )

    generate_clicked = st.button("Generate Summary")

    if generate_clicked:
        if not transcript or not transcript.strip():
            st.error("Please paste a meeting transcript or project update first.")
            st.stop()

        prompt = f"""
Summarize the following into a structured project update.

Rules:
- Ignore filler or side conversation
- Focus on meaningful updates
- Be concise and professional

Return:

Summary:
Key Points:
Risks / Blockers:
Action Items:

Input:
{transcript}
"""

        with st.spinner("Generating summary..."):
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=prompt,
            )

        st.session_state["meeting_summary_output"] = response.output_text

# ---------- OUTPUT ----------
with col2:
    st.subheader("Generated summary")

    if st.session_state["meeting_summary_output"]:
        st.markdown(
            f'<div class="answer-card">{st.session_state["meeting_summary_output"]}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="empty-state">No summary yet. Paste input on the left and click Generate Summary.</div>',
            unsafe_allow_html=True,
        )

# ---------- SPACING ----------
st.markdown("<div style='height: 120px;'></div>", unsafe_allow_html=True)