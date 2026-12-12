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
