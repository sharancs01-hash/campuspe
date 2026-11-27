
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
