import streamlit as st
from pdfminer.high_level import extract_text
from skills_db import skills

st.title("🤖 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type="pdf")

if uploaded_file:

    text = extract_text(uploaded_file)

    text = text.lower()

    found_skills = []

    for skill in skills:
        if skill in text:
            found_skills.append(skill)

    st.subheader("Detected Skills")
    st.write(found_skills)

    score = len(found_skills) / len(skills) * 100

    st.subheader("Resume Score")
    st.write(f"{round(score,2)} %")

    missing = list(set(skills) - set(found_skills))

    st.subheader("Missing Skills")
    st.write(missing[:5])

    st.subheader("Suggestion")

    if score > 60:
        st.success("Good resume for AI/ML roles.")
    else:
        st.warning("Consider adding more AI/ML related skills.")