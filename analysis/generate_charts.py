#!/usr/bin/env python3
"""
Generates publication-ready PNG charts from analysis/results.json using Pillow.
Charts are rendered at 2x resolution and downsampled with LANCZOS for crisp edges.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ANALYSIS_DIR = Path(__file__).resolve().parent
RESULTS_PATH = ANALYSIS_DIR / "results.json"
CHARTS_DIR = ANALYSIS_DIR / "charts"

FONT_REG_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

# Palette
BG = "#FFFFFF"
TEXT = "#1E293B"
MUTED = "#64748B"
GRID = "#E2E8F0"
AXIS = "#94A3B8"
PRIMARY = "#2563EB"
PRIMARY_DARK = "#1D4ED8"
ACCENT = "#0F766E"
WARN = "#DC2626"
NEUTRAL_LINE = "#EA580C"
SOFT_BLUE = "#93C5FD"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD_PATH if bold else FONT_REG_PATH
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def save_aa(img: Image.Image, path: Path, scale: int = 2) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    out = img.resize((img.width // scale, img.height // scale), Image.Resampling.LANCZOS)
    out.save(path, format="PNG", optimize=True)


def draw_dashed_line(
    draw: ImageDraw.ImageDraw,
    p0: tuple[float, float],
    p1: tuple[float, float],
    fill: str,
    width: int = 3,
    dash: int = 14,
    gap: int = 10,
) -> None:
    x0, y0 = p0
    x1, y1 = p1
    dist = math.hypot(x1 - x0, y1 - y0)
    if dist == 0:
        return
    dx, dy = (x1 - x0) / dist, (y1 - y0) / dist
    pos = 0.0
    while pos < dist:
        end = min(pos + dash, dist)
        draw.line(
            [(x0 + dx * pos, y0 + dy * pos), (x0 + dx * end, y0 + dy * end)],
            fill=fill,
            width=width,
        )
        pos += dash + gap


def text_size(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=fnt)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


# ---------------------------------------------------------------------------
# Chart 1: Construct Means & SDs
# ---------------------------------------------------------------------------

def chart_construct_means(results: dict) -> None:
    S = 2
    W, H = 960 * S, 560 * S
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = font(22 * S, bold=True)
    f_sub = font(14 * S)
    f_label = font(14 * S, bold=True)
    f_tick = font(13 * S)
    f_val = font(13 * S, bold=True)

    draw.text((48 * S, 28 * S), "Perceived Information Quality and Trust (N = 50)", fill=TEXT, font=f_title)
    draw.text(
        (48 * S, 58 * S),
        "Construct means with ±1 SD error bars on a 1–5 Likert scale (dashed line = neutral midpoint 3.00)",
        fill=MUTED,
        font=f_sub,
    )

    # Order: 4 dimensions sorted by mean desc, then Overall IQ, then Trust
    by_code = {r["Code"]: r for r in results["construct_descriptives"]}
    ordered = [by_code["REL"], by_code["REV"], by_code["CLA"], by_code["TIM"], by_code["IQ"], by_code["TRU"]]

    left = 245 * S
    right = 885 * S
    top = 110 * S
    bottom = 485 * S
    plot_w = right - left

    def x_pos(val: float) -> float:
        return left + (val - 1.0) / 4.0 * plot_w

    # Grid lines at 1, 2, 3, 4, 5
    for v in [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]:
        x = x_pos(v)
        draw.line([(x, top), (x, bottom)], fill=GRID, width=1 * S)
        if v in (1.0, 2.0, 3.0, 4.0, 5.0):
            lbl = f"{v:.1f}"
            tw, _ = text_size(draw, lbl, f_tick)
            draw.text((x - tw / 2, bottom + 10 * S), lbl, fill=MUTED, font=f_tick)

    # Neutral line at 3.0
    x3 = x_pos(3.0)
    draw_dashed_line(draw, (x3, top - 8 * S), (x3, bottom), fill=NEUTRAL_LINE, width=2 * S)
    tw, _ = text_size(draw, "Neutral (3.00)", f_tick)
    draw.text((x3 - tw / 2, top - 28 * S), "Neutral (3.00)", fill=NEUTRAL_LINE, font=f_tick)

    row_h = (bottom - top) / len(ordered)
    bar_h = row_h * 0.52

    for i, r in enumerate(ordered):
        cy = top + (i + 0.5) * row_h
        code = r["Code"]
        m = r["Mean"]
        sd = r["SD"]

        if code == "TIM":
            color = WARN
        elif code == "IQ":
            color = PRIMARY_DARK
        elif code == "TRU":
            color = ACCENT
        else:
            color = PRIMARY

        # Bar from 1.0 to Mean
        x0 = x_pos(1.0)
        x1 = x_pos(m)
        draw.rounded_rectangle(
            [x0, cy - bar_h / 2, x1, cy + bar_h / 2],
            radius=4 * S,
            fill=color,
        )

        # Error bar (Mean - SD to Mean + SD)
        ex0 = x_pos(max(1.0, m - sd))
        ex1 = x_pos(min(5.0, m + sd))
        draw.line([(ex0, cy), (ex1, cy)], fill=TEXT, width=2 * S)
        cap = 7 * S
        draw.line([(ex0, cy - cap), (ex0, cy + cap)], fill=TEXT, width=2 * S)
        draw.line([(ex1, cy - cap), (ex1, cy + cap)], fill=TEXT, width=2 * S)

        # Label on left
        lbl = f"{r['Construct']} ({code})"
        tw, th = text_size(draw, lbl, f_label)
        draw.text((left - tw - 14 * S, cy - th / 2), lbl, fill=TEXT, font=f_label)

        # Value annotation to right of error bar (with subtle white backing over grid/dashed line)
        val_txt = f"M = {m:.2f} (SD = {sd:.2f})"
        vw, vh = text_size(draw, val_txt, f_val)
        vx = ex1 + 10 * S
        vy = cy - vh / 2
        draw.rectangle([vx - 3 * S, vy - 2 * S, vx + vw + 3 * S, vy + vh + 2 * S], fill=BG)
        draw.text((vx, vy), val_txt, fill=TEXT, font=f_val)

    # Axes
    draw.line([(left, top), (left, bottom)], fill=AXIS, width=2 * S)
    draw.line([(left, bottom), (right, bottom)], fill=AXIS, width=2 * S)

    ax_lbl = "Mean Score (1 = Strongly Disagree, 5 = Strongly Agree)"
    tw, _ = text_size(draw, ax_lbl, f_tick)
    draw.text(((left + right - tw) / 2, bottom + 36 * S), ax_lbl, fill=MUTED, font=f_tick)

    save_aa(img, CHARTS_DIR / "01_construct_means.png", scale=S)


# ---------------------------------------------------------------------------
# Chart 2: Pearson Correlation Matrix Heatmap
# ---------------------------------------------------------------------------

def lerp_color(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


def chart_correlation_heatmap(results: dict) -> None:
    S = 2
    W, H = 780 * S, 680 * S
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = font(21 * S, bold=True)
    f_sub = font(13 * S)
    f_hdr = font(14 * S, bold=True)
    f_cell = font(14 * S, bold=True)
    f_sig = font(11 * S)

    draw.text((45 * S, 26 * S), "Pearson Correlation Matrix (N = 50)", fill=TEXT, font=f_title)
    draw.text(
        (45 * S, 54 * S),
        "All pairwise correlations between Information Quality dimensions and Trust are positive (*** p < 0.001)",
        fill=MUTED,
        font=f_sub,
    )

    codes = ["REL", "CLA", "REV", "TIM", "IQ", "TRU"]
    pm = results["pearson_matrix"]

    left = 110 * S
    top = 125 * S
    cell = 84 * S

    low_rgb = (239, 246, 255)   # #EFF6FF
    high_rgb = (29, 78, 216)    # #1D4ED8

    for i, c1 in enumerate(codes):
        # Row header
        tw, th = text_size(draw, c1, f_hdr)
        draw.text((left - tw - 16 * S, top + i * cell + (cell - th) / 2), c1, fill=TEXT, font=f_hdr)
        # Col header
        tw, th = text_size(draw, c1, f_hdr)
        draw.text((left + i * cell + (cell - tw) / 2, top - th - 14 * S), c1, fill=TEXT, font=f_hdr)

        for j, c2 in enumerate(codes):
            r = pm[c1][c2]["r"]
            p = pm[c1][c2]["p"]
            x0 = left + j * cell
            y0 = top + i * cell

            if i == j:
                fill_rgb = (226, 232, 240)
                txt_color = MUTED
                val_str = "1.00"
                sig_str = ""
            else:
                # Scale r from 0.40..1.00 for clear contrast
                t = (r - 0.40) / 0.60
                fill_rgb = lerp_color(low_rgb, high_rgb, t)
                txt_color = "#FFFFFF" if t > 0.52 else TEXT
                val_str = f"{r:.2f}"
                sig_str = "***" if p < 0.001 else ("**" if p < 0.01 else ("*" if p < 0.05 else ""))

            draw.rectangle([x0 + 2 * S, y0 + 2 * S, x0 + cell - 2 * S, y0 + cell - 2 * S], fill=fill_rgb, outline=BG, width=2 * S)

            vw, vh = text_size(draw, val_str, f_cell)
            draw.text((x0 + (cell - vw) / 2, y0 + (cell - vh) / 2 - (7 * S if sig_str else 0)), val_str, fill=txt_color, font=f_cell)
            if sig_str:
                sw, sh = text_size(draw, sig_str, f_sig)
                draw.text((x0 + (cell - sw) / 2, y0 + cell / 2 + 6 * S), sig_str, fill=txt_color, font=f_sig)

    # Legend bar on right
    lx = left + len(codes) * cell + 34 * S
    ly0 = top + 10 * S
    lh = len(codes) * cell - 20 * S
    lw = 22 * S
    for k in range(int(lh)):
        t = 1.0 - k / lh
        col = lerp_color(low_rgb, high_rgb, t)
        draw.line([(lx, ly0 + k), (lx + lw, ly0 + k)], fill=col, width=1)
    draw.rectangle([lx, ly0, lx + lw, ly0 + lh], outline=AXIS, width=1 * S)
    for label, frac in [("1.00", 0.0), ("0.70", 0.5), ("0.40", 1.0)]:
        draw.text((lx + lw + 8 * S, ly0 + frac * lh - 7 * S), label, fill=MUTED, font=f_sig)

    note = "REL = Reliability, CLA = Clarity, REV = Relevance, TIM = Timeliness, IQ = Overall Information Quality, TRU = Trust"
    draw.text((45 * S, top + len(codes) * cell + 22 * S), note, fill=MUTED, font=f_sig)

    save_aa(img, CHARTS_DIR / "02_correlation_heatmap.png", scale=S)


# ---------------------------------------------------------------------------
# Chart 3: Scatter Plot & Simple Linear Regression (IQ -> Trust)
# ---------------------------------------------------------------------------

def chart_iq_vs_trust(results: dict) -> None:
    S = 2
    W, H = 900 * S, 600 * S
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = font(21 * S, bold=True)
    f_sub = font(14 * S)
    f_tick = font(13 * S)
    f_box = font(13 * S, bold=True)

    draw.text((60 * S, 26 * S), "Overall Information Quality vs. Students' Trust (N = 50)", fill=TEXT, font=f_title)
    draw.text(
        (60 * S, 55 * S),
        "Simple linear regression showing perceived Information Quality predicting Trust in the AAU Portal",
        fill=MUTED,
        font=f_sub,
    )

    iq = results["composite_scores"]["IQ"]
    tru = results["composite_scores"]["TRU"]
    reg = results["simple_regression"]
    b0 = reg["coefficients"][0]["B"]
    b1 = reg["coefficients"][1]["B"]
    r2 = reg["R2"]
    r = reg["R"]

    left = 100 * S
    right = 840 * S
    top = 105 * S
    bottom = 510 * S

    def xp(v: float) -> float:
        return left + (v - 0.8) / 4.4 * (right - left)

    def yp(v: float) -> float:
        return bottom - (v - 0.8) / 4.4 * (bottom - top)

    # Grid
    for v in [1.0, 2.0, 3.0, 4.0, 5.0]:
        x = xp(v)
        y = yp(v)
        draw.line([(x, top), (x, bottom)], fill=GRID, width=1 * S)
        draw.line([(left, y), (right, y)], fill=GRID, width=1 * S)
        lbl = f"{v:.1f}"
        tw, th = text_size(draw, lbl, f_tick)
        draw.text((x - tw / 2, bottom + 10 * S), lbl, fill=MUTED, font=f_tick)
        draw.text((left - tw - 12 * S, y - th / 2), lbl, fill=MUTED, font=f_tick)

    # Regression line across observed IQ range
    x_min, x_max = min(iq), max(iq)
    draw.line(
        [(xp(x_min), yp(b0 + b1 * x_min)), (xp(x_max), yp(b0 + b1 * x_max))],
        fill=WARN,
        width=3 * S,
    )

    # Points
    rad = 6 * S
    for xi, yi in zip(iq, tru):
        cx, cy = xp(xi), yp(yi)
        draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=PRIMARY, outline=BG, width=3)

    # Axes
    draw.line([(left, top), (left, bottom)], fill=AXIS, width=2 * S)
    draw.line([(left, bottom), (right, bottom)], fill=AXIS, width=2 * S)

    # Axis labels
    xlbl = "Overall Information Quality (Composite Mean, 1–5)"
    tw, _ = text_size(draw, xlbl, f_tick)
    draw.text(((left + right - tw) / 2, bottom + 38 * S), xlbl, fill=TEXT, font=f_tick)
    draw.text((22 * S, top - 24 * S), "Trust (1–5)", fill=TEXT, font=f_tick)

    # Annotation box (top-left inside plot)
    bx0, by0 = left + 22 * S, top + 18 * S
    bx1, by1 = bx0 + 305 * S, by0 + 98 * S
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=8 * S, fill="#F8FAFC", outline="#CBD5E1", width=1 * S)
    lines = [
        f"Trust = {b0:.2f} + {b1:.2f} × IQ",
        f"r = {r:.3f},  R² = {r2:.3f} (62.7% variance)",
        f"F(1, 48) = {reg['anova']['F']:.2f},  p < 0.0001",
    ]
    for idx, ln in enumerate(lines):
        draw.text((bx0 + 14 * S, by0 + 12 * S + idx * 27 * S), ln, fill=TEXT, font=f_box)

    save_aa(img, CHARTS_DIR / "03_iq_vs_trust_regression.png", scale=S)


# ---------------------------------------------------------------------------
# Chart 4: Multiple Regression Standardized Beta Coefficients
# ---------------------------------------------------------------------------

def chart_multiple_regression_beta(results: dict) -> None:
    S = 2
    W, H = 920 * S, 480 * S
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = font(21 * S, bold=True)
    f_sub = font(14 * S)
    f_lbl = font(14 * S, bold=True)
    f_tick = font(13 * S)
    f_val = font(13 * S, bold=True)

    mreg = results["multiple_regression"]
    draw.text((48 * S, 26 * S), "Unique Predictors of Trust: Multiple Linear Regression", fill=TEXT, font=f_title)
    draw.text(
        (48 * S, 55 * S),
        f"Standardized coefficients (β); Full model R² = {mreg['R2']:.3f} (Adj. R² = {mreg['adj_R2']:.3f}), F(4, 45) = {mreg['anova']['F']:.2f}, p < 0.0001",
        fill=MUTED,
        font=f_sub,
    )

    labels = {"REL": "Reliability (REL)", "CLA": "Clarity (CLA)", "REV": "Relevance (REV)", "TIM": "Timeliness (TIM)"}
    preds = [c for c in mreg["coefficients"] if c["predictor"] != "Intercept"]
    preds.sort(key=lambda c: c["Beta"], reverse=True)

    left = 205 * S
    right = 845 * S
    top = 112 * S
    bottom = 400 * S

    def xp(v: float) -> float:
        return left + (v / 0.80) * (right - left)

    for v in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
        x = xp(v)
        draw.line([(x, top), (x, bottom)], fill=GRID, width=1 * S)
        lbl = f"{v:.1f}"
        tw, _ = text_size(draw, lbl, f_tick)
        draw.text((x - tw / 2, bottom + 10 * S), lbl, fill=MUTED, font=f_tick)

    row_h = (bottom - top) / len(preds)
    bar_h = row_h * 0.52

    for i, c in enumerate(preds):
        cy = top + (i + 0.5) * row_h
        beta = c["Beta"]
        p = c["p"]
        if p < 0.05:
            col = ACCENT
            sig = f"β = {beta:.3f} (p = {p:.4f}, significant)"
        elif p < 0.10:
            col = PRIMARY
            sig = f"β = {beta:.3f} (p = {p:.4f}, marginal)"
        else:
            col = "#94A3B8"
            sig = f"β = {beta:.3f} (p = {p:.4f}, n.s.)"

        draw.rounded_rectangle([xp(0.0), cy - bar_h / 2, xp(beta), cy + bar_h / 2], radius=4 * S, fill=col)

        lbl = labels[c["predictor"]]
        tw, th = text_size(draw, lbl, f_lbl)
        draw.text((left - tw - 14 * S, cy - th / 2), lbl, fill=TEXT, font=f_lbl)

        _, vh = text_size(draw, sig, f_val)
        draw.text((xp(beta) + 10 * S, cy - vh / 2), sig, fill=TEXT, font=f_val)

    draw.line([(left, top), (left, bottom)], fill=AXIS, width=2 * S)
    draw.line([(left, bottom), (right, bottom)], fill=AXIS, width=2 * S)

    xlbl = "Standardized Regression Coefficient (β)"
    tw, _ = text_size(draw, xlbl, f_tick)
    draw.text(((left + right - tw) / 2, bottom + 36 * S), xlbl, fill=MUTED, font=f_tick)

    save_aa(img, CHARTS_DIR / "04_multiple_regression_beta.png", scale=S)


def main() -> None:
    with RESULTS_PATH.open(encoding="utf-8") as f:
        results = json.load(f)
    chart_construct_means(results)
    chart_correlation_heatmap(results)
    chart_iq_vs_trust(results)
    chart_multiple_regression_beta(results)
    print("Generated 4 charts in", CHARTS_DIR)


if __name__ == "__main__":
    main()
