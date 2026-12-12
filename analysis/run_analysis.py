#!/usr/bin/env python3
"""
Statistical analysis for:
"The Effect of Information Quality on Students' Trust in the Addis Ababa
University Student Information Portal"

Reads ../data/cleaned_survey_data.xlsx using only the Python standard library,
computes descriptive statistics, internal consistency (Cronbach's alpha),
correlation matrices (Pearson & Spearman), simple and multiple linear
regression models, and regression assumption diagnostics, and saves output
tables to analysis/tables/ and analysis/results.json.
"""

from __future__ import annotations

import csv
import json
import math
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = REPO_ROOT / "data" / "cleaned_survey_data.xlsx"
ANALYSIS_DIR = Path(__file__).resolve().parent
TABLES_DIR = ANALYSIS_DIR / "tables"

CONSTRUCTS = {
    "REL": ("Reliability", ["REL1", "REL2", "REL3", "REL4"]),
    "CLA": ("Clarity", ["CLA1", "CLA2", "CLA3", "CLA4"]),
    "REV": ("Relevance", ["REV1", "REV2", "REV3", "REV4"]),
    "TIM": ("Timeliness", ["TIM1", "TIM2", "TIM3", "TIM4"]),
    "TRU": ("Trust", ["TRU1", "TRU2", "TRU3", "TRU4"]),
}
IQ_DIMS = ["REL", "CLA", "REV", "TIM"]
ALL_CONSTRUCTS = ["REL", "CLA", "REV", "TIM", "IQ", "TRU"]
CONSTRUCT_LABELS = {
    "REL": "Reliability",
    "CLA": "Clarity",
    "REV": "Relevance",
    "TIM": "Timeliness",
    "IQ": "Overall Information Quality",
    "TRU": "Trust",
}


# ---------------------------------------------------------------------------
# Data loading (pure stdlib xlsx reader)
# ---------------------------------------------------------------------------

def load_xlsx(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    ns = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        strings = [
            "".join(t.text or "" for t in si.findall(".//main:t", ns))
            for si in ss_root.findall("main:si", ns)
        ]
        sh_root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        raw_rows: list[list[str]] = []
        for row_el in sh_root.findall(".//main:sheetData/main:row", ns):
            vals: list[str] = []
            for c_el in row_el.findall("main:c", ns):
                cell_type = c_el.attrib.get("t")
                v_el = c_el.find("main:v", ns)
                if v_el is None or v_el.text is None:
                    vals.append("")
                elif cell_type == "s":
                    vals.append(strings[int(v_el.text)])
                else:
                    vals.append(v_el.text)
            raw_rows.append(vals)

    headers = [h.strip().rstrip(":") for h in raw_rows[0]]
    records = [dict(zip(headers, r)) for r in raw_rows[1:] if any(x != "" for x in r)]
    return headers, records


# ---------------------------------------------------------------------------
# Mathematical / statistical helpers (pure stdlib)
# ---------------------------------------------------------------------------

def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def variance(xs: list[float], ddof: int = 1) -> float:
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - ddof)


def stdev(xs: list[float], ddof: int = 1) -> float:
    return math.sqrt(variance(xs, ddof=ddof))


def median(xs: list[float]) -> float:
    s = sorted(xs)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 == 1 else (s[mid - 1] + s[mid]) / 2.0


def percentile(xs: list[float], p: float) -> float:
    s = sorted(xs)
    k = (len(s) - 1) * (p / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return s[int(k)]
    return s[f] * (c - k) + s[c] * (k - f)


def skewness(xs: list[float]) -> float:
    """Adjusted Fisher-Pearson sample skewness (matches Excel SKEW / SPSS)."""
    n = len(xs)
    m = mean(xs)
    s = stdev(xs, ddof=1)
    if s == 0:
        return 0.0
    return (n / ((n - 1) * (n - 2))) * sum(((x - m) / s) ** 3 for x in xs)


def excess_kurtosis(xs: list[float]) -> float:
    """Sample excess kurtosis (matches Excel KURT / SPSS)."""
    n = len(xs)
    m = mean(xs)
    s = stdev(xs, ddof=1)
    if s == 0:
        return 0.0
    m4 = sum(((x - m) / s) ** 4 for x in xs)
    term1 = (n * (n + 1)) / ((n - 1) * (n - 2) * (n - 3)) * m4
    term2 = (3 * (n - 1) ** 2) / ((n - 2) * (n - 3))
    return term1 - term2


def _betacf(a: float, b: float, x: float) -> float:
    max_iter = 200
    eps = 3.0e-12
    fpmin = 1.0e-30
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta function I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_pvalue_two_tailed(t_stat: float, df: int) -> float:
    x = df / (df + t_stat * t_stat)
    return betainc(df / 2.0, 0.5, x)


def f_pvalue_right(f_stat: float, df1: int, df2: int) -> float:
    if f_stat <= 0.0:
        return 1.0
    x = df2 / (df2 + df1 * f_stat)
    return betainc(df2 / 2.0, df1 / 2.0, x)


def chi2_pvalue_right(chi2_stat: float, df: int) -> float:
    """Upper-tail p-value for chi-square via regularized gamma Q(df/2, x/2)."""
    if chi2_stat <= 0.0:
        return 1.0
    a = df / 2.0
    x = chi2_stat / 2.0
    if x < a + 1.0:
        # Series representation for P(a, x), then Q = 1 - P
        ap = a
        term = 1.0 / a
        total = term
        for _ in range(200):
            ap += 1.0
            term *= x / ap
            total += term
            if abs(term) < abs(total) * 1e-12:
                break
        p = total * math.exp(-x + a * math.log(x) - math.lgamma(a))
        return max(0.0, min(1.0, 1.0 - p))
    # Continued fraction for Q(a, x)
    fpmin = 1e-30
    b = x + 1.0 - a
    c = 1.0 / fpmin
    d = 1.0 / b
    h = d
    for i in range(1, 200):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < fpmin:
            d = fpmin
        c = b + an / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-12:
            break
    q = math.exp(-x + a * math.log(x) - math.lgamma(a)) * h
    return max(0.0, min(1.0, q))


def t_critical_95(df: int) -> float:
    """Two-tailed 95% t critical value via bisection."""
    lo, hi = 1.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if t_pvalue_two_tailed(mid, df) > 0.05:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def pearson_r(xs: list[float], ys: list[float]) -> tuple[float, float, float]:
    n = len(xs)
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    r = num / den if den > 0 else 0.0
    r = max(-1.0, min(1.0, r))
    if abs(r) >= 1.0:
        return r, float("inf"), 0.0
    df = n - 2
    t_stat = r * math.sqrt(df / (1.0 - r * r))
    p_val = t_pvalue_two_tailed(t_stat, df)
    return r, t_stat, p_val


def average_ranks(xs: list[float]) -> list[float]:
    indexed = sorted(enumerate(xs), key=lambda pair: pair[1])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = avg_rank
        i = j + 1
    return ranks


def spearman_rho(xs: list[float], ys: list[float]) -> tuple[float, float, float]:
    return pearson_r(average_ranks(xs), average_ranks(ys))


def cronbach_alpha(item_columns: list[list[float]]) -> float:
    k = len(item_columns)
    n = len(item_columns[0])
    item_vars = sum(variance(col, ddof=1) for col in item_columns)
    totals = [sum(item_columns[j][i] for j in range(k)) for i in range(n)]
    total_var = variance(totals, ddof=1)
    if total_var == 0:
        return 0.0
    return (k / (k - 1)) * (1.0 - item_vars / total_var)


# ---------------------------------------------------------------------------
# Matrix algebra & OLS regression
# ---------------------------------------------------------------------------

def mat_transpose(a: list[list[float]]) -> list[list[float]]:
    return [list(col) for col in zip(*a)]


def mat_mul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    bt = mat_transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def mat_inv(matrix: list[list[float]]) -> list[list[float]]:
    n = len(matrix)
    aug = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]
        piv_val = aug[col][col]
        if abs(piv_val) < 1e-12:
            raise ValueError("Singular matrix in OLS inversion")
        aug[col] = [v / piv_val for v in aug[col]]
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                aug[r] = [aug[r][c] - factor * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def ols_regression(x_cols: list[list[float]], x_names: list[str], y: list[float]) -> dict:
    n = len(y)
    k = len(x_cols)
    X = [[1.0] + [x_cols[j][i] for j in range(k)] for i in range(n)]
    Y = [[yi] for yi in y]

    Xt = mat_transpose(X)
    XtX = mat_mul(Xt, X)
    XtX_inv = mat_inv(XtX)
    XtY = mat_mul(Xt, Y)
    beta_mat = mat_mul(XtX_inv, XtY)
    betas = [row[0] for row in beta_mat]

    y_hat = [sum(X[i][j] * betas[j] for j in range(k + 1)) for i in range(n)]
    residuals = [y[i] - y_hat[i] for i in range(n)]

    y_mean = mean(y)
    sst = sum((yi - y_mean) ** 2 for yi in y)
    ssr = sum((yh - y_mean) ** 2 for yh in y_hat)
    sse = sum(r ** 2 for r in residuals)

    df_reg = k
    df_res = n - k - 1
    msr = ssr / df_reg
    mse = sse / df_res
    f_stat = msr / mse if mse > 0 else float("inf")
    f_pval = f_pvalue_right(f_stat, df_reg, df_res)

    r2 = ssr / sst if sst > 0 else 0.0
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / df_res
    r_mult = math.sqrt(max(0.0, r2))
    std_err_est = math.sqrt(mse)

    t_crit = t_critical_95(df_res)
    sd_y = stdev(y, ddof=1)

    coef_names = ["Intercept"] + x_names
    coefficients = []
    for j, name in enumerate(coef_names):
        se = math.sqrt(mse * XtX_inv[j][j])
        t_stat = betas[j] / se if se > 0 else float("inf")
        p_val = t_pvalue_two_tailed(t_stat, df_res)
        ci_low = betas[j] - t_crit * se
        ci_high = betas[j] + t_crit * se
        std_beta = None if j == 0 else betas[j] * (stdev(x_cols[j - 1], ddof=1) / sd_y)
        coefficients.append({
            "predictor": name,
            "B": betas[j],
            "SE": se,
            "Beta": std_beta,
            "t": t_stat,
            "p": p_val,
            "ci95_low": ci_low,
            "ci95_high": ci_high,
        })

    # Diagnostics
    # 1. Durbin-Watson
    dw = sum((residuals[i] - residuals[i - 1]) ** 2 for i in range(1, n)) / sse if sse > 0 else 0.0

    # 2. Normality of residuals (Jarque-Bera + skewness/kurtosis)
    res_m = mean(residuals)
    m2 = sum((r - res_m) ** 2 for r in residuals) / n
    m3 = sum((r - res_m) ** 3 for r in residuals) / n
    m4 = sum((r - res_m) ** 4 for r in residuals) / n
    jb_skew = m3 / (m2 ** 1.5) if m2 > 0 else 0.0
    jb_kurt = (m4 / (m2 ** 2)) - 3.0 if m2 > 0 else 0.0
    jb_stat = (n / 6.0) * (jb_skew ** 2 + (jb_kurt ** 2) / 4.0)
    jb_pval = math.exp(-jb_stat / 2.0)  # exact for chi2(df=2)

    # 3. Breusch-Pagan test for homoscedasticity
    res_sq = [r ** 2 for r in residuals]
    bp_aux = _ols_r2_only(x_cols, res_sq)
    bp_stat = n * bp_aux
    bp_pval = chi2_pvalue_right(bp_stat, k)

    # 4. Multicollinearity (VIF & Tolerance) when k >= 2
    vifs = {}
    if k >= 2:
        for j, name in enumerate(x_names):
            other_cols = [x_cols[m] for m in range(k) if m != j]
            r2_j = _ols_r2_only(other_cols, x_cols[j])
            tol = max(1e-12, 1.0 - r2_j)
            vifs[name] = {"tolerance": tol, "vif": 1.0 / tol}

    return {
        "n": n,
        "k": k,
        "R": r_mult,
        "R2": r2,
        "adj_R2": adj_r2,
        "std_error_estimate": std_err_est,
        "anova": {
            "df_regression": df_reg,
            "df_residual": df_res,
            "df_total": n - 1,
            "SS_regression": ssr,
            "SS_residual": sse,
            "SS_total": sst,
            "MS_regression": msr,
            "MS_residual": mse,
            "F": f_stat,
            "p": f_pval,
        },
        "coefficients": coefficients,
        "diagnostics": {
            "durbin_watson": dw,
            "residual_skewness": skewness(residuals),
            "residual_excess_kurtosis": excess_kurtosis(residuals),
            "jarque_bera_stat": jb_stat,
            "jarque_bera_p": jb_pval,
            "breusch_pagan_stat": bp_stat,
            "breusch_pagan_p": bp_pval,
            "vif": vifs,
        },
        "fitted": y_hat,
        "residuals": residuals,
    }


def _ols_r2_only(x_cols: list[list[float]], y: list[float]) -> float:
    n = len(y)
    k = len(x_cols)
    X = [[1.0] + [x_cols[j][i] for j in range(k)] for i in range(n)]
    Y = [[yi] for yi in y]
    Xt = mat_transpose(X)
    betas = [row[0] for row in mat_mul(mat_mul(mat_inv(mat_mul(Xt, X)), Xt), Y)]
    y_hat = [sum(X[i][j] * betas[j] for j in range(k + 1)) for i in range(n)]
    y_mean = mean(y)
    sst = sum((yi - y_mean) ** 2 for yi in y)
    ssr = sum((yh - y_mean) ** 2 for yh in y_hat)
    return ssr / sst if sst > 0 else 0.0


# ---------------------------------------------------------------------------
# CSV export helpers
# ---------------------------------------------------------------------------

def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def fmt(val: float | None, digits: int = 4) -> str:
    if val is None:
        return ""
    return f"{val:.{digits}f}"


def fmt_p(p: float) -> str:
    if p < 0.0001:
        return "<0.0001"
    return f"{p:.4f}"


# ---------------------------------------------------------------------------
# Main analysis pipeline
# ---------------------------------------------------------------------------

def main() -> None:
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    headers, records = load_xlsx(DATA_PATH)
    n = len(records)

    # 1. Demographics
    demo_rows = []
    demographics = {}
    demo_order = {
        "Year": ["2nd year", "3rd year", "4th year"],
        "Gender": ["Female", "Male"],
        "Frequency": [
            "Daily",
            "Weekly",
            "Monthly",
            "Only during registration or grade release periods",
        ],
    }
    for var, order in demo_order.items():
        counts = Counter(r[var] for r in records)
        demographics[var] = []
        for cat in order:
            c = counts.get(cat, 0)
            pct = 100.0 * c / n
            entry = {"Variable": var, "Category": cat, "Frequency": c, "Percentage": round(pct, 2)}
            demo_rows.append(entry)
            demographics[var].append(entry)
    write_csv(TABLES_DIR / "demographics.csv", ["Variable", "Category", "Frequency", "Percentage"], demo_rows)

    # 2. Item-level descriptive statistics
    item_columns: dict[str, list[float]] = {}
    item_rows = []
    for code, (label, items) in CONSTRUCTS.items():
        for item in items:
            vals = [float(r[item]) for r in records]
            item_columns[item] = vals
            dist = Counter(int(v) for v in vals)
            item_rows.append({
                "Construct": label,
                "Item": item,
                "N": n,
                "Mean": round(mean(vals), 4),
                "SD": round(stdev(vals), 4),
                "Median": round(median(vals), 2),
                "Min": int(min(vals)),
                "Max": int(max(vals)),
                "SD_1": dist.get(1, 0),
                "D_2": dist.get(2, 0),
                "N_3": dist.get(3, 0),
                "A_4": dist.get(4, 0),
                "SA_5": dist.get(5, 0),
            })
    write_csv(
        TABLES_DIR / "item_descriptives.csv",
        ["Construct", "Item", "N", "Mean", "SD", "Median", "Min", "Max", "SD_1", "D_2", "N_3", "A_4", "SA_5"],
        item_rows,
    )

    # 3. Composite construct scores & reliability (Cronbach's alpha)
    construct_scores: dict[str, list[float]] = {}
    for code, (_, items) in CONSTRUCTS.items():
        construct_scores[code] = [mean([item_columns[it][i] for it in items]) for i in range(n)]
    iq_items_all = [it for code in IQ_DIMS for it in CONSTRUCTS[code][1]]
    construct_scores["IQ"] = [mean([item_columns[it][i] for it in iq_items_all]) for i in range(n)]

    # Save respondent-level composite scores for reproducibility
    comp_rows = []
    for i, r in enumerate(records):
        comp_rows.append({
            "Respondent": i + 1,
            "Year": r["Year"],
            "Gender": r["Gender"],
            "Frequency": r["Frequency"],
            "REL": round(construct_scores["REL"][i], 4),
            "CLA": round(construct_scores["CLA"][i], 4),
            "REV": round(construct_scores["REV"][i], 4),
            "TIM": round(construct_scores["TIM"][i], 4),
            "IQ": round(construct_scores["IQ"][i], 4),
            "TRU": round(construct_scores["TRU"][i], 4),
        })
    write_csv(
        TABLES_DIR / "composite_scores.csv",
        ["Respondent", "Year", "Gender", "Frequency", "REL", "CLA", "REV", "TIM", "IQ", "TRU"],
        comp_rows,
    )

    construct_rows = []
    reliability_summary = {}
    for code in ALL_CONSTRUCTS:
        vals = construct_scores[code]
        if code == "IQ":
            items = iq_items_all
        else:
            items = CONSTRUCTS[code][1]
        alpha = cronbach_alpha([item_columns[it] for it in items])
        reliability_summary[code] = alpha
        construct_rows.append({
            "Code": code,
            "Construct": CONSTRUCT_LABELS[code],
            "Items": len(items),
            "N": n,
            "Mean": round(mean(vals), 4),
            "SD": round(stdev(vals), 4),
            "Median": round(median(vals), 4),
            "IQR": round(percentile(vals, 75) - percentile(vals, 25), 4),
            "Min": round(min(vals), 4),
            "Max": round(max(vals), 4),
            "Skewness": round(skewness(vals), 4),
            "Excess_Kurtosis": round(excess_kurtosis(vals), 4),
            "Cronbach_Alpha": round(alpha, 4),
        })
    write_csv(
        TABLES_DIR / "construct_descriptives_and_reliability.csv",
        [
            "Code", "Construct", "Items", "N", "Mean", "SD", "Median", "IQR",
            "Min", "Max", "Skewness", "Excess_Kurtosis", "Cronbach_Alpha",
        ],
        construct_rows,
    )

    # 4. Correlation matrices (Pearson & Spearman)
    pearson_matrix = {}
    spearman_matrix = {}
    corr_rows = []
    for c1 in ALL_CONSTRUCTS:
        pearson_matrix[c1] = {}
        spearman_matrix[c1] = {}
        for c2 in ALL_CONSTRUCTS:
            pr, pt, pp = pearson_r(construct_scores[c1], construct_scores[c2])
            sr, st, sp = spearman_rho(construct_scores[c1], construct_scores[c2])
            pearson_matrix[c1][c2] = {"r": pr, "t": pt, "p": pp}
            spearman_matrix[c1][c2] = {"rho": sr, "t": st, "p": sp}
            if c1 != c2 and c2 == "TRU":
                corr_rows.append({
                    "Predictor": CONSTRUCT_LABELS[c1],
                    "Code": c1,
                    "Pearson_r": round(pr, 4),
                    "Pearson_t": round(pt, 4),
                    "Pearson_p": fmt_p(pp),
                    "Spearman_rho": round(sr, 4),
                    "Spearman_p": fmt_p(sp),
                })
    write_csv(
        TABLES_DIR / "correlations_with_trust.csv",
        ["Predictor", "Code", "Pearson_r", "Pearson_t", "Pearson_p", "Spearman_rho", "Spearman_p"],
        corr_rows,
    )

    # Full Pearson matrix CSV
    pmatrix_rows = []
    for c1 in ALL_CONSTRUCTS:
        row = {"Construct": c1}
        for c2 in ALL_CONSTRUCTS:
            row[c2] = round(pearson_matrix[c1][c2]["r"], 4)
        pmatrix_rows.append(row)
    write_csv(TABLES_DIR / "pearson_correlation_matrix.csv", ["Construct"] + ALL_CONSTRUCTS, pmatrix_rows)

    # 5. Regression Models
    # Model 1: Simple Linear Regression (Overall IQ -> Trust)
    simple_reg = ols_regression([construct_scores["IQ"]], ["IQ"], construct_scores["TRU"])

    # Model 2: Multiple Linear Regression (REL, CLA, REV, TIM -> Trust)
    multi_reg = ols_regression(
        [construct_scores[c] for c in IQ_DIMS],
        IQ_DIMS,
        construct_scores["TRU"],
    )

    # Export regression coefficients CSV
    reg_coef_rows = []
    for model_name, model in [("Simple (IQ -> TRU)", simple_reg), ("Multiple (4 Dimensions -> TRU)", multi_reg)]:
        vifs = model["diagnostics"]["vif"]
        for c in model["coefficients"]:
            pred = c["predictor"]
            reg_coef_rows.append({
                "Model": model_name,
                "Predictor": CONSTRUCT_LABELS.get(pred, pred),
                "B": round(c["B"], 4),
                "SE": round(c["SE"], 4),
                "Beta": "" if c["Beta"] is None else round(c["Beta"], 4),
                "t": round(c["t"], 4),
                "p": fmt_p(c["p"]),
                "CI95_Low": round(c["ci95_low"], 4),
                "CI95_High": round(c["ci95_high"], 4),
                "Tolerance": round(vifs[pred]["tolerance"], 4) if pred in vifs else "",
                "VIF": round(vifs[pred]["vif"], 4) if pred in vifs else "",
            })
    write_csv(
        TABLES_DIR / "regression_coefficients.csv",
        ["Model", "Predictor", "B", "SE", "Beta", "t", "p", "CI95_Low", "CI95_High", "Tolerance", "VIF"],
        reg_coef_rows,
    )

    # Export model summaries & diagnostics CSV
    model_sum_rows = []
    for model_name, model in [("Simple (IQ -> TRU)", simple_reg), ("Multiple (4 Dimensions -> TRU)", multi_reg)]:
        a = model["anova"]
        d = model["diagnostics"]
        model_sum_rows.append({
            "Model": model_name,
            "N": model["n"],
            "R": round(model["R"], 4),
            "R2": round(model["R2"], 4),
            "Adj_R2": round(model["adj_R2"], 4),
            "SEE": round(model["std_error_estimate"], 4),
            "F": round(a["F"], 4),
            "df1": a["df_regression"],
            "df2": a["df_residual"],
            "F_p": fmt_p(a["p"]),
            "Durbin_Watson": round(d["durbin_watson"], 4),
            "Jarque_Bera_p": fmt_p(d["jarque_bera_p"]),
            "Breusch_Pagan_p": fmt_p(d["breusch_pagan_p"]),
        })
    write_csv(
        TABLES_DIR / "regression_model_summary.csv",
        [
            "Model", "N", "R", "R2", "Adj_R2", "SEE", "F", "df1", "df2",
            "F_p", "Durbin_Watson", "Jarque_Bera_p", "Breusch_Pagan_p",
        ],
        model_sum_rows,
    )

    # Save full JSON results for charting & verification
    results = {
        "n": n,
        "demographics": demographics,
        "item_descriptives": item_rows,
        "construct_descriptives": construct_rows,
        "pearson_matrix": pearson_matrix,
        "spearman_matrix": spearman_matrix,
        "correlations_with_trust": corr_rows,
        "simple_regression": simple_reg,
        "multiple_regression": multi_reg,
        "composite_scores": construct_scores,
    }
    with (ANALYSIS_DIR / "results.json").open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    # Print readable console report
    print(f"=== AAU Student Information Portal Survey Analysis (N = {n}) ===\n")
    print("1. CONSTRUCT DESCRIPTIVES & RELIABILITY (Cronbach's Alpha)")
    for row in construct_rows:
        print(
            f"  {row['Code']:<4} ({row['Construct']:<27}): "
            f"Mean={row['Mean']:.2f}, SD={row['SD']:.2f}, "
            f"Median={row['Median']:.2f}, Alpha={row['Cronbach_Alpha']:.3f}"
        )

    print("\n2. CORRELATIONS WITH TRUST (TRU)")
    for row in corr_rows:
        print(
            f"  {row['Code']:<4} ({row['Predictor']:<27}): "
            f"Pearson r={row['Pearson_r']:.4f} (p={row['Pearson_p']}), "
            f"Spearman rho={row['Spearman_rho']:.4f} (p={row['Spearman_p']})"
        )

    print("\n3. SIMPLE LINEAR REGRESSION: Overall IQ -> Trust")
    sa = simple_reg["anova"]
    print(
        f"  R={simple_reg['R']:.4f}, R^2={simple_reg['R2']:.4f}, Adj R^2={simple_reg['adj_R2']:.4f}, "
        f"F({sa['df_regression']},{sa['df_residual']})={sa['F']:.4f}, p={fmt_p(sa['p'])}"
    )
    for c in simple_reg["coefficients"]:
        print(
            f"  {c['predictor']:<10}: B={c['B']:.4f}, SE={c['SE']:.4f}, "
            f"Beta={fmt(c['Beta'], 4):<7}, t={c['t']:.4f}, p={fmt_p(c['p'])}"
        )
    sd = simple_reg["diagnostics"]
    print(
        f"  Diagnostics: DW={sd['durbin_watson']:.4f}, "
        f"JB p={fmt_p(sd['jarque_bera_p'])}, BP p={fmt_p(sd['breusch_pagan_p'])}"
    )

    print("\n4. MULTIPLE LINEAR REGRESSION: REL, CLA, REV, TIM -> Trust")
    ma = multi_reg["anova"]
    print(
        f"  R={multi_reg['R']:.4f}, R^2={multi_reg['R2']:.4f}, Adj R^2={multi_reg['adj_R2']:.4f}, "
        f"F({ma['df_regression']},{ma['df_residual']})={ma['F']:.4f}, p={fmt_p(ma['p'])}"
    )
    for c in multi_reg["coefficients"]:
        vif_str = ""
        if c["predictor"] in multi_reg["diagnostics"]["vif"]:
            vif_str = f", VIF={multi_reg['diagnostics']['vif'][c['predictor']]['vif']:.3f}"
        print(
            f"  {c['predictor']:<10}: B={c['B']:.4f}, SE={c['SE']:.4f}, "
            f"Beta={fmt(c['Beta'], 4):<7}, t={c['t']:.4f}, p={fmt_p(c['p'])}{vif_str}"
        )
    md = multi_reg["diagnostics"]
    print(
        f"  Diagnostics: DW={md['durbin_watson']:.4f}, "
        f"JB p={fmt_p(md['jarque_bera_p'])}, BP p={fmt_p(md['breusch_pagan_p'])}"
    )


if __name__ == "__main__":
    main()
