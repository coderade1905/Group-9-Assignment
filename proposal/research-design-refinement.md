# Research Design Refinement

This document sets out the final implementation details of our approved proposal, "The Effect of Information Quality on Students' Trust in the AAU Student Information Portal". The research problem, objectives, research questions, and methodology remain as approved. Only the practical details of sampling, participants, procedure, and ethics have been made more specific.

## 1. Research design

We used a quantitative, cross-sectional survey design. Data was collected once, at a single point in time, through a structured questionnaire. This design lets us examine statistical relationships between perceived information quality and trust, but it cannot show cause and effect.

## 2. Participant criteria

To take part, a student had to:

- be an undergraduate Information Systems student at Addis Ababa University,
- have used the AAU Student Information Portal, and
- agree to take part voluntarily.

The first question of the questionnaire checked these conditions.

## 3. Sampling strategy

- We used convenience sampling, meaning we invited students who were easy to reach and willing to respond. The questionnaire was shared through Telegram groups of Information Systems students.
- We set a target of at least 30 valid responses, which was the number we could realistically reach in the time available. Because the sample is not random, the findings are interpreted for the students who took part and are not generalized to all AAU students.

## 4. Procedure

1. The questionnaire was first pilot-tested with a small group of students and revised where needed (see `pilot-study/`).
2. The final Google Form was shared with eligible students on Telegram. Data collection closed on 11 December 2026 with 50 responses.
3. Responses were exported to Excel, cleaned, and anonymized before any analysis was done (see `data/`).

## 5. Ethical considerations

- Participation was voluntary, and students confirmed their consent at the start of the form.
- No names or student IDs were collected.
- Responses were used only for this academic project.
- The dataset stored in this repository is anonymized.

## 6. Data analysis plan

The approved proposal named Microsoft Excel or SPSS for the analysis. The responses were cleaned in Excel, and the statistical analysis was then carried out with a Python script (see `analysis/`).

- Frequencies, percentages, means, and standard deviations were used to summarize the responses.
- Cronbach's alpha was used to check the internal consistency of each scale.
- Pearson and Spearman correlations were used to examine the relationship between perceived information quality and trust.
- Simple and multiple linear regression were used to test whether perceived information quality predicts trust.
