# Statistical Analysis — AAU Student Information Portal Survey

This folder contains the complete statistical analysis of [cleaned_survey_data.xlsx](../data/cleaned_survey_data.xlsx) ($N = 50$ valid responses from undergraduate Information Systems students at Addis Ababa University) for the study **"The Effect of Information Quality on Students’ Trust in the Addis Ababa University Student Information Portal."**

## Files in This Folder

| File / Directory | Description |
| --- | --- |
| `run_analysis.py` | Self-contained Python 3 script (standard library only) computing descriptive statistics, Cronbach's alpha, Pearson & Spearman correlations, simple & multiple OLS regressions, and assumption diagnostics. |
| `generate_charts.py` | Script generating publication-ready PNG charts from `results.json`. |
| `results.json` | Machine-readable JSON output of all computed statistics. |
| `tables/` | Clean CSV tables ready for Excel, the final report, or slides (`demographics.csv`, `item_descriptives.csv`, `composite_scores.csv`, `construct_descriptives_and_reliability.csv`, `correlations_with_trust.csv`, `pearson_correlation_matrix.csv`, `regression_coefficients.csv`, `regression_model_summary.csv`). |
| `charts/` | High-resolution charts (`01_construct_means.png`, `02_correlation_heatmap.png`, `03_iq_vs_trust_regression.png`, `04_multiple_regression_beta.png`). |

### How to Reproduce
```bash
python3 analysis/run_analysis.py
python3 analysis/generate_charts.py
```

---

## 1. Sample Demographics ($N = 50$)

| Variable | Category | Frequency ($n$) | Percentage (%) |
| --- | --- | ---: | ---: |
| **Year of Study** | 2nd year | 15 | 30.0% |
| | 3rd year | 29 | 58.0% |
| | 4th year | 6 | 12.0% |
| **Gender** | Female | 26 | 52.0% |
| | Male | 24 | 48.0% |
| **Portal Usage Frequency** | Daily | 2 | 4.0% |
| | Weekly | 3 | 6.0% |
| | Monthly | 7 | 14.0% |
| | Only during registration or grade release periods | 38 | 76.0% |

**Summary:** The sample is nearly balanced by gender (52.0% female, 48.0% male) and predominantly composed of 3rd-year (58.0%) and 2nd-year (30.0%) Information Systems students. Most respondents (76.0%) only use the portal during peak administrative periods (registration or grade release).

---

## 2. Perceived Information Quality, Trust, and Scale Reliability (Answers RQ1)

Composite scores were computed as the mean of each construct's four 5-point Likert items (`1 = Strongly Disagree` to `5 = Strongly Agree`). Overall Information Quality (`IQ`) is the mean of all 16 IQ items (`REL1–4`, `CLA1–4`, `REV1–4`, `TIM1–4`).

| Construct | Code | Items | Mean ($M$) | $SD$ | Median | Min | Max | Cronbach's $\alpha$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reliability | `REL` | 4 | 2.64 | 0.84 | 2.75 | 1.25 | 4.50 | 0.750 |
| Relevance | `REV` | 4 | 2.53 | 0.83 | 2.25 | 1.00 | 4.00 | 0.792 |
| Clarity | `CLA` | 4 | 2.49 | 0.99 | 2.50 | 1.00 | 4.25 | 0.893 |
| Timeliness | `TIM` | 4 | 2.16 | 0.74 | 2.12 | 1.00 | 3.75 | 0.711 |
| **Overall Information Quality** | **`IQ`** | **16** | **2.46** | **0.73** | **2.38** | **1.31** | **3.88** | **0.922** |
| **Trust** | **`TRU`** | **4** | **2.45** | **1.04** | **2.38** | **1.00** | **4.75** | **0.924** |

![Perceived Information Quality and Trust](charts/01_construct_means.png)

**Key Takeaways (RQ1):**
- **Reliability of measurement:** Every construct exceeds the standard $\alpha \ge 0.70$ threshold (ranging from $0.711$ for Timeliness to $0.924$ for Trust), confirming good-to-excellent internal consistency.
- **Below-neutral perceptions across the board:** All four information quality dimensions, overall Information Quality ($M = 2.46, SD = 0.73$), and Trust ($M = 2.45, SD = 1.04$) fall **below the scale midpoint of 3.00**.
- **Highest vs. lowest rated dimensions:** Students rated **Reliability** highest ($M = 2.64$, with `REL1` being the only individual item above 3.00 at $M = 3.22$) and **Timeliness** lowest ($M = 2.16$, with `TIM3` scoring lowest overall at $M = 2.02$).

---

## 3. Correlation Analysis (Relationship Between Information Quality and Trust)

Both Pearson's $r$ and Spearman's rank correlation $\rho$ (as a non-parametric robustness check) show strong, statistically significant positive associations between every Information Quality dimension and Trust ($N = 50$, all $p < 0.0001$).

| Predictor | Pearson $r$ | $t(48)$ | $p$-value | Spearman $\rho$ | $p$-value |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Overall Information Quality (`IQ`)** | **0.7920** | **8.99** | **< 0.0001** | **0.7966** | **< 0.0001** |
| Timeliness (`TIM`) | 0.7848 | 8.77 | < 0.0001 | 0.8040 | < 0.0001 |
| Reliability (`REL`) | 0.6877 | 6.56 | < 0.0001 | 0.6817 | < 0.0001 |
| Relevance (`REV`) | 0.6560 | 6.02 | < 0.0001 | 0.6625 | < 0.0001 |
| Clarity (`CLA`) | 0.6248 | 5.54 | < 0.0001 | 0.6079 | < 0.0001 |

![Pearson Correlation Matrix](charts/02_correlation_heatmap.png)

---

## 4. Regression Analysis (Answers RQ2)

### 4.1 Simple Linear Regression: Overall Information Quality $\rightarrow$ Trust
- **Model Fit:** $R = 0.792$, **$R^2 = 0.627$**, Adjusted $R^2 = 0.620$, $SEE = 0.644$
- **ANOVA:** $F(1, 48) = 80.80$, $p < 0.0001$

| Predictor | $B$ | $SE$ | $\beta$ | $t$ | $p$-value | 95% CI |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Intercept | -0.3177 | 0.3211 | — | -0.99 | 0.3273 | [-0.9633, 0.3279] |
| Overall Information Quality (`IQ`) | 1.1274 | 0.1254 | 0.7920 | 8.99 | < 0.0001 | [0.8752, 1.3796] |

![Overall Information Quality vs. Trust](charts/03_iq_vs_trust_regression.png)

**Interpretation:** Perceived Information Quality significantly predicts students' trust in the AAU Student Information Portal, explaining **62.7% of the variance in Trust**. Each 1-point increase in perceived Information Quality is associated with a $1.13$-point increase in Trust (on the 1–5 scale).

---

### 4.2 Multiple Linear Regression: Four IQ Dimensions $\rightarrow$ Trust
- **Model Fit:** $R = 0.819$, **$R^2 = 0.671$**, Adjusted $R^2 = 0.642$, $SEE = 0.625$
- **ANOVA:** $F(4, 45) = 22.93$, $p < 0.0001$

| Predictor | $B$ | $SE$ | $\beta$ | $t$ | $p$-value | 95% CI | Tolerance | VIF |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Intercept | -0.3797 | 0.3219 | — | -1.18 | 0.2444 | [-1.0280, 0.2686] | — | — |
| **Timeliness (`TIM`)** | **0.7100** | **0.1968** | **0.5047** | **3.61** | **0.0008** | **[0.3137, 1.1063]** | 0.374 | 2.676 |
| Reliability (`REL`) | 0.2995 | 0.1579 | 0.2399 | 1.90 | 0.0643 | [-0.0185, 0.6176] | 0.457 | 2.188 |
| Relevance (`REV`) | 0.1329 | 0.1630 | 0.1056 | 0.82 | 0.4194 | [-0.1954, 0.4612] | 0.436 | 2.295 |
| Clarity (`CLA`) | 0.0681 | 0.1320 | 0.0649 | 0.52 | 0.6087 | [-0.1978, 0.3339] | 0.462 | 2.164 |

![Multiple Linear Regression Standardized Beta Coefficients](charts/04_multiple_regression_beta.png)

**Interpretation:** Together, the four information quality dimensions explain **67.1% of the variance in Trust** (Adjusted $R^2 = 64.2\%$). When all four dimensions are entered simultaneously:
- **Timeliness (`TIM`)** is the strongest and only statistically significant unique predictor of trust ($\beta = 0.505, p = 0.0008$).
- **Reliability (`REL`)** shows a positive, marginally significant unique effect ($\beta = 0.240, p = 0.0643$).
- **Relevance (`REV`)** and **Clarity (`CLA`)** correlate strongly with trust individually ($r = 0.656$ and $r = 0.625$), but do not contribute statistically significant unique variance beyond Timeliness and Reliability because the four dimensions are moderately intercorrelated ($r = 0.62\text{–}0.71$).

---

## 5. Regression Assumption Checks

All key OLS assumptions were verified prior to interpreting the regression models:

| Assumption | Diagnostic | Simple Model | Multiple Model | Status |
| --- | --- | --- | --- | --- |
| Independence of residuals | Durbin-Watson (ideal $\approx 2.0$) | 2.002 | 1.971 | Met |
| Normality of residuals | Jarque-Bera test ($p > 0.05$) | $p = 0.272$ | $p = 0.134$ | Met |
| Homoscedasticity | Breusch-Pagan test ($p > 0.05$) | $p = 0.344$ | $p = 0.238$ | Met |
| No severe multicollinearity | Max VIF (threshold $< 5.0$) | N/A | 2.676 | Met |

---

## 6. Note on Scope & Interpretation
Consistent with [research-design-refinement.md](../proposal/research-design-refinement.md), because this study uses a cross-sectional survey design and convenience sampling ($N = 50$ undergraduate Information Systems students), these results establish strong **statistical associations and predictive power** rather than causal proof, and should be interpreted for the participating IS students rather than generalized to all AAU students.
