# Group 9 Assignment

**The Effect of Information Quality on Students' Trust in the Addis Ababa University Student Information Portal**

This repository holds the proposal, survey instrument, pilot notes, anonymized dataset, statistical analysis, meeting notes, presentation slides, and final report for our Group 9 research project with undergraduate Information Systems students at Addis Ababa University ($N = 50$).

## Repository Structure

| Folder | Contents |
| --- | --- |
| [`proposal/`](proposal/README.md) | Approved research proposal and refined study design (sampling, criteria, procedure, ethics). |
| [`instruments/`](instruments/README.md) | Final Google Forms questionnaire (`questionnaire-final.pdf`) and item source documentation. |
| [`pilot-study/`](pilot-study/README.md) | Notes from pilot testing the survey with 9 IS students and the resulting wording fix. |
| [`data/`](data/README.md) | Anonymized, numeric dataset (`cleaned_survey_data.xlsx`, $N = 50$) and collection timeline. |
| [`analysis/`](analysis/README.md) | Python scripts, `results.json`, summary CSV tables (`tables/`), and PNG charts (`charts/`). |
| [`references/`](references/README.md) | APA 7th edition reference list and how each source supports the study. |
| [`meeting-notes/`](meeting-notes/README.md) | Short 1-minute team meeting notes. |
| [`presentation/`](presentation/README.md) | Final presentation slide deck (`slides.pptx`) using the generated charts. |
| [`report/`](report/README.md) | Final written research report. |

## Software & Datasets Used

- **Survey & Data Preparation:** Google Forms (questionnaire delivery) and Excel (`.xlsx` export, cleaning, and anonymization).
- **Analysis & Visualization:** Python 3 — standard library only (`csv`, `json`, `math`, `zipfile`, `xml.etree.ElementTree`) in `analysis/run_analysis.py`, and **Pillow** (`PIL`) in `analysis/generate_charts.py`.
- **Primary Dataset:** [`data/cleaned_survey_data.xlsx`](data/cleaned_survey_data.xlsx) — Anonymized dataset of $N = 50$ valid responses from undergraduate Information Systems students at Addis Ababa University (`1–5` Likert ratings across 20 items and 3 demographic/usage fields).
- **Derived Outputs:** [`analysis/results.json`](analysis/results.json) and 8 CSV summary tables in [`analysis/tables/`](analysis/tables/).

## Reproducing the Analysis

The analysis scripts use Python 3 (standard library for `run_analysis.py`):

```bash
python3 analysis/run_analysis.py
python3 analysis/generate_charts.py
```

Outputs are saved to `analysis/results.json`, `analysis/tables/`, and `analysis/charts/`.

## AI Usage Declaration

AI tools were used in a supporting role during this project to assist with:
- Writing and debugging the Python scripts for statistical analysis and chart generation (`analysis/`).
- Structuring, formatting, and editing repository documentation (`README.md`, `meeting-notes/`, `report/`, and `presentation/`).

All research design, questionnaire administration, pilot testing, data collection ($N = 50$), and final verification of all statistical results, interpretations, and written content were carried out and approved by Group 9 members.

**How Outputs Were Verified:**
- Re-ran `analysis/run_analysis.py` and `analysis/generate_charts.py` directly against `data/cleaned_survey_data.xlsx` and cross-checked all reported numbers against `analysis/results.json` and `analysis/tables/*.csv`.
- Checked statistical validity using scale reliability (Cronbach's $\alpha$), non-parametric Spearman correlations alongside Pearson's $r$, and OLS assumption diagnostics (Durbin-Watson, Jarque-Bera, Breusch-Pagan, and VIF).
- Manually reviewed all generated charts, tables, and written sections against the approved proposal and final dataset.
