# Experiment log

## Run 1 — reproducible synthetic baseline

| Setting | Value |
|---|---|
| Dataset generator seed | 2026 |
| Training seed | 42 |
| Dataset | 2,160 synthetic resume/job pairs, 18 job titles across 7 role families |
| Split | Grouped by complete job title; 1,080 train / 480 validation / 600 test |
| Model selection | Validation macro-F1 |
| Selected model | Random Forest (structured features) |
| Test accuracy | 0.892 |
| Test balanced accuracy | 0.891 |
| Test macro-F1 | 0.894 |
| Test weighted-F1 | 0.890 |
| Test log loss | 0.285 |
| Test multiclass Brier score | 0.159 |
| Test errors | 65 / 600 (10.8%) |
| Train-fit accuracy | 0.981 |
| Train-to-test accuracy gap | 0.089 |

Held-out titles: BI Developer, Backend Developer, CRM Specialist, Cybersecurity Analyst and DevOps Engineer.

The strongest baseline is not expected to transfer automatically to real applicant data. The result is measured against synthetic rubric labels generated in the same repository. See `reports/` for the exact per-model comparison, confusion matrix, row-level predictions, role-slice performance, EDA and error/challenge cases.

Training environment versions are written to `reports/training_summary.json` and stored in the artifact bundle.
