import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("AI Project Status Generator")

updates = st.text_area("Paste project updates here")

if st.button("Generate Status Report"):

    prompt = f"""
You are an experienced program manager.

Convert the following project updates into an executive status report.

Project Updates:
{updates}

Return output in this format:

Executive Summary:
2–3 sentences summarizing overall project status.

Risks:
- bullet list of risks

Next Steps:
- bullet list of recommended next actions
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    st.write(response.output_text)