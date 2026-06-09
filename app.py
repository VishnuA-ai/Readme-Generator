import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# -----------------------
# Load Environment
# -----------------------
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except:
        st.error("Groq API Key not configured.")
        st.stop()

client = Groq(api_key=api_key)

# -----------------------
# Page Config
# -----------------------
st.set_page_config(
    page_title="README Generator",
    page_icon="📄",
    layout="wide"
)

# -----------------------
# Dark UI
# -----------------------
st.markdown("""
<style>

.stApp{
background:#0e1117;
color:white;
}

.main-title{
text-align:center;
font-size:42px;
font-weight:bold;
color:white;
}

.sub-title{
text-align:center;
color:#9ca3af;
margin-bottom:30px;
}

.stButton>button{
width:100%;
background:#2563eb;
color:white;
border:none;
border-radius:10px;
height:50px;
font-size:18px;
font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
'<p class="main-title">📄 README Generator</p>',
unsafe_allow_html=True
)

st.markdown(
'<p class="sub-title">Generate Professional GitHub README Files</p>',
unsafe_allow_html=True
)

# -----------------------
# Inputs
# -----------------------

col1, col2 = st.columns(2)

with col1:

    project_name = st.text_input("Project Name")

    description = st.text_area(
        "Project Description",
        height=120
    )

    features = st.text_area(
        "Features (One Per Line)",
        height=150
    )

with col2:

    installation = st.text_area(
        "Installation Steps",
        height=120
    )

    usage = st.text_area(
        "Usage",
        height=120
    )

    tech_stack = st.text_input(
        "Tech Stack"
    )

    license_name = st.selectbox(
        "License",
        [
            "MIT",
            "Apache 2.0",
            "GPL",
            "BSD",
            "None"
        ]
    )

# -----------------------
# Generate Button
# -----------------------

if st.button("🚀 Generate README"):

    prompt = f"""
Create a professional GitHub README.

Project Name:
{project_name}

Description:
{description}

Features:
{features}

Installation:
{installation}

Usage:
{usage}

Tech Stack:
{tech_stack}

License:
{license_name}

Generate:

# Title
# Description
# Features
# Installation
# Usage
# Tech Stack
# License
# Future Improvements

Use proper markdown formatting.
"""

    with st.spinner("Generating README..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ],
            temperature=0.4
        )

        readme_content = response.choices[0].message.content

    st.success("README Generated Successfully")

    st.markdown("## Generated README")

    st.code(readme_content, language="markdown")

    st.download_button(
        label="📥 Download README.md",
        data=readme_content,
        file_name="README.md",
        mime="text/markdown"
    )