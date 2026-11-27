"""Simple Streamlit UI for the CampusPe candidate/job matching prototype."""
from __future__ import annotations

import io
import json
from pathlib import Path

import streamlit as st
from pypdf import PdfReader

from campuspe_matcher import predict

st.set_page_config(page_title="CampusPe Candidate Matcher", page_icon="🎯", layout="wide")
st.title("Candidate–Job Suitability Matcher")
st.caption("Experimental ML prototype · synthetic training data · human review required")
st.warning(
    "This tool is a research prototype, not a hiring decision system. Its model was trained on synthetic data, "
    "not CampusPe applicants. Do not use its score to accept or reject a real candidate."
)

left, right = st.columns(2)
with left:
    st.subheader("Resume")
    upload = st.file_uploader("Upload resume PDF", type=["pdf"])
    resume_text = st.text_area("Or paste resume text", height=280, placeholder="Paste the resume content here...")
    if upload is not None:
        try:
            reader = PdfReader(io.BytesIO(upload.getvalue()))
            extracted = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
            if extracted:
                resume_text = extracted
                st.success(f"Extracted text from {len(reader.pages)} PDF page(s).")
            else:
                st.error("No selectable text was found in this PDF. Use a text-based PDF or paste the resume text.")
        except Exception as exc:
            st.error(f"Could not read this PDF: {exc}")
with right:
    st.subheader("Job description")
    job_text = st.text_area(
        "Paste the full job description", height=355,
        placeholder=("Job Title: Data Analyst\nRequired skills: SQL, Python, Excel\n"
                     "Experience: 2 years of relevant experience\nEducation: Bachelor's degree"),
    )

if st.button("Evaluate suitability", type="primary", use_container_width=True):
    if not resume_text.strip() or not job_text.strip():
        st.error("Please provide both a resume and a job description.")
    else:
        try:
            result = predict(resume_text, job_text)
            st.divider()
            st.subheader("Prediction")
            c1, c2, c3 = st.columns(3)
            c1.metric("Matching score", f"{result['matching_score']:.1f} / 100")
            c2.metric("Suitability", result["suitability"])
            top_prob = max(result["class_probabilities"].values())
            c3.metric("Top class confidence", f"{top_prob:.1%}")
            st.progress(result["matching_score"] / 100)

            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Matched skills**")
                st.write(", ".join(result["matched_skills"]) if result["matched_skills"] else "No recognized overlapping skills.")
                st.markdown("**Missing explicit mandatory requirements**")
                st.write(", ".join(result["missing_mandatory_requirements"]) if result["missing_mandatory_requirements"] else "None detected (or no explicit mandatory list was found).")
            with c2:
                st.markdown("**Experience assessment**")
                st.json(result["experience_assessment"])
                st.markdown("**Qualification assessment**")
                st.json(result["qualification_assessment"])

            st.markdown("**Class probabilities**")
            st.bar_chart(result["class_probabilities"])
            st.markdown("**Prediction explanation**")
            for item in result["prediction_explanation"]:
                st.write(f"• {item}")
            st.markdown("**Reliability notes**")
            for item in result["reliability_notes"]:
                st.info(item)
            st.download_button(
                "Download prediction JSON", data=json.dumps(result, indent=2),
                file_name="candidate_match_result.json", mime="application/json",
            )
        except FileNotFoundError as exc:
            st.error(str(exc))
        except Exception as exc:
            st.exception(exc)

st.divider()
st.caption("Score definition: 100 × [P(Suitable) + 0.55 × P(Partially Suitable)]. This is an ordinal model index, not a hiring probability.")
st.caption("Missing or unrecognized information is reported as unknown where possible; it is not automatically treated as a confirmed mismatch.")
