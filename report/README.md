# Research Report

**Title:** The Effect of Information Quality on Students' Trust in the Addis Ababa University Student Information Portal  
**Course:** Research and Technical Writing (Section 02)  
**Department:** Department of Information Systems, College of Natural and Computational Sciences (CNCS), Addis Ababa University  
**Submitted to:** Ermias Abebe  

**Group 9 Members:**
1. Kaleab Belayhun (`UGR/7539/17`)
2. Mayaye Seifu (`UGR/9405/17`)
3. Merian Wonde (`UGR/4426/17`)
4. Filimon Tetemke (`UGR/1717/17`)
5. Yosen Girma (`UGR/1758/17`)

---

## 1. Introduction

### 1.1 Background of the Study
Information systems play an important role in higher education by supporting how academic and administrative information is managed and shared. Student information portals give students a single place to check academic records, registration details, announcements, and other university updates. Because students depend on this information for day-to-day university tasks and academic decisions, the quality of the information on the portal matters.

Information quality refers to how well the information provided by a system meets users' needs and expectations. In the Information Systems Success Model, DeLone and McLean (2003) identify information quality as one of the main dimensions of system success. In this study, information quality is examined through four dimensions:
- **Reliability:** whether the information is dependable and accurate.
- **Clarity:** how easily students can understand the information provided.
- **Relevance:** how well the information meets students' academic and administrative needs.
- **Timeliness:** whether the information is available and updated when students need it.

Information quality may also affect students' trust in the portal—that is, their confidence in the portal and their willingness to rely on its information without having to double-check elsewhere. Previous studies have looked at information quality, satisfaction, usefulness, and trust in university portals (Alkhateeb & Abdalla, 2023; Bervell et al., 2026; Kedir, 2018; Zaineldeen & Hongbo, 2021). However, most of these studies focused on satisfaction or continued use rather than specifically testing how the four dimensions of information quality relate to trust among undergraduate Information Systems students at Addis Ababa University (AAU).

### 1.2 Problem Statement
Although the AAU Student Information Portal gives students access to academic and administrative information, having the portal available does not automatically mean students find its information reliable, clear, relevant, and timely. If the information does not meet expectations, students may lose confidence in the portal. This study examines how undergraduate Information Systems students at AAU perceive the quality of information on the portal and whether perceived information quality predicts their trust in the system.

### 1.3 Research Questions
- **RQ1:** How do undergraduate Information Systems students perceive the reliability, clarity, relevance, and timeliness of academic and administrative information provided through the Addis Ababa University Student Information Portal?
- **RQ2:** To what extent does perceived information quality predict undergraduate Information Systems students' trust in the Addis Ababa University Student Information Portal?

### 1.4 Research Objectives
**General Objective:**
- To examine the effect of information quality on students' trust in the Addis Ababa University Student Information Portal.

**Specific Objectives:**
1. To assess undergraduate Information Systems students' perceptions of the reliability, clarity, relevance, and timeliness of academic and administrative information provided through the portal.
2. To examine whether perceived information quality predicts undergraduate Information Systems students' trust in the portal.

---

## 2. Literature Review Summary

- **DeLone and McLean (2003)** established information quality as a core part of evaluating information system success.
- **Kedir (2018)** studied portal satisfaction among 314 students in the College of Business and Economics at AAU, providing local context on university portal services at AAU.
- **Alkhateeb and Abdalla (2023)** showed that information quality significantly affects perceived usefulness and satisfaction in university portals.
- **Zaineldeen and Hongbo (2021)** included trust in studying student information systems and found that trust strongly influences student satisfaction.
- **Bervell et al. (2026)** examined portal functionality, information display, and system performance in relation to student satisfaction and continued-use intentions.

---

## 3. Methodology

### 3.1 Research Design
This study uses a quantitative, cross-sectional survey design. Data was collected once through a structured questionnaire to examine statistical relationships between perceived information quality and students' trust. Because the design is cross-sectional, it can identify statistical relationships and prediction, but it cannot establish cause and effect.

### 3.2 Population and Sampling
The target population consists of undergraduate Information Systems students at Addis Ababa University who have used the AAU Student Information Portal and agreed to take part voluntarily. We used convenience sampling by sharing the survey link through Information Systems student Telegram groups. Because the sample is not random, the findings apply to the participating students rather than all AAU students.

### 3.3 Instrument and Pilot Study
Data was collected using a structured, self-administered Google Form (see `../instruments/instrument-description.md` and `../instruments/questionnaire-final.pdf`) with 23 rating/profile items plus a consent/eligibility check:
- **Background and usage (3 items):** Academic year, gender, and frequency of portal use.
- **Information quality and trust (20 items):** 4 items each for Reliability (`REL1`–`REL4`, adapted from DeLone & McLean, 2003; Kedir, 2018), Clarity (`CLA1`–`CLA4`, adapted from DeLone & McLean, 2003; Bervell et al., 2026), Relevance (`REV1`–`REV4`, adapted from DeLone & McLean, 2003; Alkhateeb & Abdalla, 2023), Timeliness (`TIM1`–`TIM4`, adapted from DeLone & McLean, 2003; Kedir, 2018), and Trust (`TRU1`–`TRU4`, adapted from Zaineldeen & Hongbo, 2021), measured on a 5-point Likert scale from `1` (Strongly Disagree) to `5` (Strongly Agree).

Before launching the main survey, we conducted a pilot study on **December 8, 2026** with **9 AAU Information Systems undergraduate students** (average completion time: about 3 minutes). Based on participant feedback:
- In the second Reliability item (`REL2`), the word *"dependable"* was changed to *"consistent and trustworthy"* to make the statement clearer.
- All survey items were verified as required before wider distribution.

### 3.4 Data Collection and Preparation
- **December 9, 2026:** Reached 30 responses, meeting our minimum target sample size.
- **December 11, 2026:** Closed data collection with **50 valid responses**.
- **Data Cleaning & Ethics:** Participation was voluntary and anonymous, with no names or student IDs collected. Timestamps and consent columns were removed, Likert-scale responses were converted into numeric values (`1–5`), and the anonymized dataset was saved to `../data/cleaned_survey_data.xlsx`.

### 3.5 Data Analysis
The cleaned data was analyzed using descriptive statistics (frequencies, percentages, means, and standard deviations) and Cronbach's alpha for internal consistency (**RQ1**), followed by Pearson and Spearman correlations and simple and multiple linear regression with assumption diagnostics (**RQ2**). Full scripts, tables, and charts are available in `../analysis/`.

---

## 4. Results and Analysis

### 4.1 Participant Background and Portal Usage (`N = 50`)

| Variable | Category | Frequency (`n`) | Percentage |
| :--- | :--- | :---: | :---: |
| **Year of Study** | 2nd year | 15 | 30.0% |
| | 3rd year | 29 | 58.0% |
| | 4th year | 6 | 12.0% |
| **Gender** | Female | 26 | 52.0% |
| | Male | 24 | 48.0% |
| **Usage Frequency** | Only during registration or grade release periods | 38 | 76.0% |
| | Monthly | 7 | 14.0% |
| | Weekly | 3 | 6.0% |
| | Daily | 2 | 4.0% |

Most respondents were 3rd-year students (58.0%), with a nearly even gender split (52.0% female, 48.0% male). Three-quarters of the students (76.0%) reported using the portal only during registration or grade release periods.

### 4.2 Perceptions of Information Quality, Trust, and Reliability (RQ1)

| Construct (1–5 scale) | Items | Mean (`M`) | `SD` | Median | Cronbach's `α` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Reliability (`REL`)** | 4 | 2.64 | 0.84 | 2.75 | 0.750 |
| **Relevance (`REV`)** | 4 | 2.53 | 0.83 | 2.25 | 0.792 |
| **Clarity (`CLA`)** | 4 | 2.49 | 0.99 | 2.50 | 0.893 |
| **Timeliness (`TIM`)** | 4 | 2.16 | 0.74 | 2.12 | 0.711 |
| **Overall Information Quality (`IQ`)** | 16 | **2.46** | **0.73** | **2.38** | **0.922** |
| **Trust (`TRU`)** | 4 | **2.45** | **1.04** | **2.38** | **0.924** |

![Perceived Information Quality and Trust](../analysis/charts/01_construct_means.png)

All constructs exceeded the `α ≥ 0.70` internal consistency threshold (`0.711` to `0.924`). However, all four information quality dimensions, overall Information Quality (`M = 2.46`, `SD = 0.73`), and Trust (`M = 2.45`, `SD = 1.04`) scored below the scale midpoint of `3.00`. Reliability was rated highest (`M = 2.64`), while Timeliness was rated lowest (`M = 2.16`).

### 4.3 Correlation and Regression Analysis (RQ2)

**Correlations with Trust (`N = 50`, `df = 48`):**

| Predictor | Pearson `r` | `t(48)` | `p`-value | Spearman `ρ` | `p`-value |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Overall Information Quality (`IQ`)** | **0.792** | 8.99 | < 0.0001 | 0.797 | < 0.0001 |
| Timeliness (`TIM`) | 0.785 | 8.77 | < 0.0001 | 0.804 | < 0.0001 |
| Reliability (`REL`) | 0.688 | 6.56 | < 0.0001 | 0.682 | < 0.0001 |
| Relevance (`REV`) | 0.656 | 6.02 | < 0.0001 | 0.663 | < 0.0001 |
| Clarity (`CLA`) | 0.625 | 5.54 | < 0.0001 | 0.608 | < 0.0001 |

![Pearson Correlation Matrix](../analysis/charts/02_correlation_heatmap.png)

All four dimensions had strong, positive, and statistically significant correlations with Trust (`p < 0.0001`), led by Timeliness (`r = 0.785`).

**Simple Linear Regression (Overall Information Quality → Trust):**
- **Model Fit:** `R = 0.792`, `R² = 0.627` (Adjusted `R² = 0.620`), `F(1, 48) = 80.80`, `p < 0.0001`
- **Equation:** `Trust = -0.318 + 1.127 × (Overall IQ)` (`t = 8.99`, `p < 0.0001`)

![Overall Information Quality vs. Trust](../analysis/charts/03_iq_vs_trust_regression.png)

**Multiple Linear Regression (Four IQ Dimensions → Trust):**
- **Model Fit:** `R = 0.819`, `R² = 0.671` (Adjusted `R² = 0.642`), `F(4, 45) = 22.93`, `p < 0.0001`
- **Coefficients:**
  - **Timeliness (`TIM`):** `B = 0.710`, `β = 0.505`, `t = 3.61`, `p = 0.0008` (statistically significant unique predictor)
  - **Reliability (`REL`):** `B = 0.300`, `β = 0.240`, `t = 1.90`, `p = 0.0643`
  - **Relevance (`REV`):** `B = 0.133`, `β = 0.106`, `t = 0.82`, `p = 0.4194`
  - **Clarity (`CLA`):** `B = 0.068`, `β = 0.065`, `t = 0.52`, `p = 0.6087`

![Multiple Linear Regression Standardized Beta Coefficients](../analysis/charts/04_multiple_regression_beta.png)

All OLS regression assumptions were met for both models (Durbin-Watson = `2.002` / `1.971`; Jarque-Bera `p = 0.272` / `0.134`; Breusch-Pagan `p = 0.344` / `0.238`; max VIF = `2.676 < 5.0`).

---

## 5. Discussion

The findings show that undergraduate Information Systems students at AAU generally have below-neutral perceptions of the portal's information quality (`M = 2.46`) and low trust in the portal (`M = 2.45`). Timeliness stood out as the weakest area (`M = 2.16`), which fits with the fact that 76.0% of respondents only open the portal during registration or grade release periods—when delays or outdated updates are most noticeable.

At the same time, information quality strongly predicts students' trust, explaining **62.7%** of the variance in the simple model (`R² = 0.627`, `p < 0.0001`) and **67.1%** when all four dimensions are tested together (`R² = 0.671`, `p < 0.0001`). In the multiple regression model, **Timeliness** (`β = 0.505`, `p = 0.0008`) emerged as the strongest and only statistically significant unique predictor of trust, with **Reliability** (`β = 0.240`, `p = 0.0643`) showing a positive marginal effect. This supports DeLone and McLean's (2003) Information Systems Success Model and extends earlier university portal studies (Alkhateeb & Abdalla, 2023; Kedir, 2018; Zaineldeen & Hongbo, 2021) by showing that in the AAU context, improving timely updates and reliable records is central to building students' trust in the portal.

**Limitations:** Because this study used a cross-sectional design and convenience sampling of 50 Information Systems students, the results show statistical associations and prediction rather than cause and effect, and should not be generalized to all AAU students.

---

## 6. Conclusion and Recommendations

### 6.1 Conclusion
Undergraduate Information Systems students at AAU rated the portal's information quality—especially timeliness—below the neutral midpoint, and reported similarly low trust in the system. Perceived information quality strongly and significantly predicts students' trust (`R² = 0.627` overall; `R² = 0.671` across all four dimensions), with Timeliness acting as the primary unique driver of trust.

### 6.2 Recommendations
1. **Prioritize Timely Updates:** Portal administrators should ensure grades, registration schedules, and announcements are posted promptly, since timeliness had the lowest rating (`M = 2.16`) and the strongest unique effect on trust (`β = 0.505`, `p = 0.0008`).
2. **Maintain Accuracy and Consistency:** Keep academic and administrative records accurate and consistent across departments so students do not have to verify portal information through other channels.
3. **Improve Clarity and Relevance:** Present notices and academic details in clear, easy-to-follow language tailored to students' registration and academic needs.

---

## References

See [../references/README.md](../references/README.md) for the full APA 7th edition reference list.

---

## AI Usage Declaration

AI tools were used as a supporting aid to assist with Python statistical/charting scripts, structural formatting, and language editing. All research design, data collection ($N = 50$), and final review and verification of all statistical results and interpretations were performed by Group 9 members.

**Verification of Outputs:** All statistical outputs were verified by executing `analysis/run_analysis.py` and `analysis/generate_charts.py` directly on `data/cleaned_survey_data.xlsx`, cross-checking reported values against `analysis/results.json` and `analysis/tables/*.csv`, confirming OLS regression diagnostics (Durbin-Watson, Jarque-Bera, Breusch-Pagan, and VIF), and manually reviewing all tables, charts, and written interpretations.
