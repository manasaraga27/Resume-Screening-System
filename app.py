# Streamlit front‑end for the AI‑powered resume screener
import streamlit as st
from ranker import rank_resumes

st.set_page_config(page_title="AI Resume Screening System")
st.title("AI‑Powered Resume Screening System")

st.markdown("Upload one or more resumes and paste the job description, the app will return a ranked list based on semantic similarity.")

uploaded_files = st.file_uploader(
    "📄 Upload Resumes (PDF, DOCX or TXT)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True,
)

job_description = st.text_area("📝 Paste Job Description Here", height=200)

if st.button("🔍 Rank Resumes"):
    if not uploaded_files:
        st.warning("Please upload at least one resume.")
    elif not job_description.strip():
        st.warning("Please provide a job description.")
    else:
        with st.spinner("Scoring resumes…"):
            ranked = rank_resumes(uploaded_files, job_description)
        st.success("Done! ✔️")
        st.subheader("Results (highest match first)")
        for name, score in ranked:
            st.write(f"**{name}** — {score * 100:.2f}% match")