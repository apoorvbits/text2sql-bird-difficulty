"""Plain black-and-white academic visuals for the blog (5 in total, one animated)."""
import io
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
SERIF = "TeX Gyre Termes"
MONO = "DejaVu Sans Mono"
plt.rcParams.update({"font.family": SERIF, "font.size": 13, "axes.edgecolor": "black", "axes.linewidth": 0.8,
                     "xtick.color": "black", "ytick.color": "black", "axes.labelcolor": "black",
                     "mathtext.fontset": "stix"})
K, G1, G2, G3, W = "#000000", "#4D4D4D", "#8C8C8C", "#D9D9D9", "#FFFFFF"

# numbers from run/out/table1_accuracy_by_difficulty.csv and table6_label_vs_structure_fulldev.csv
LEVELS = ["simple", "moderate", "challenging"]
N = {"simple": 200, "moderate": 199, "challenging": 144}
ACC = {"Qwen2.5-Coder-14B": [66.0, 46.7, 43.8], "Qwen2.5-Coder-7B": [58.0, 35.7, 31.9],
       "Qwen2.5-Coder-3B": [49.0, 28.1, 24.3], "Llama-3.1-8B": [48.5, 24.1, 19.4]}
STYLE = {"Qwen2.5-Coder-14B": dict(color=K, ls="-", marker="o"), "Qwen2.5-Coder-7B": dict(color=G1, ls="--", marker="s"),
         "Qwen2.5-Coder-3B": dict(color=G2, ls="-.", marker="^"), "Llama-3.1-8B": dict(color=K, ls=":", marker="D")}


def rbox(ax, x, y, w, h, fc=W, ec=K, lw=1.0, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.008", fc=fc, ec=ec, lw=lw,
                                zorder=z, transform=ax.transAxes))


def to_img(fig, dpi=100):
    b = io.BytesIO(); fig.savefig(b, format="png", dpi=dpi, facecolor=W); plt.close(fig); b.seek(0)
    return Image.open(b).convert("L")


# 1 ------------------------------------------------------------------ hero / failure example
def hero():
    fig = plt.figure(figsize=(8, 4.2), facecolor=W)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.text(0.05, 0.92, "BIRD question 924 (labelled simple)", fontsize=12, color=G1, style="italic")
    ax.text(0.05, 0.84, "“Please list the exact dates on which a Formula 1 race took place\n"
            "on the Barcelona-Catalunya circuit.”", fontsize=15, va="top", linespacing=1.3)
    rbox(ax, 0.05, 0.25, 0.53, 0.40, ec=G2)
    ax.text(0.07, 0.60, "Model output (Qwen2.5-Coder-7B)", fontsize=11.5, color=G1)
    code = ["SELECT T1.date FROM races AS T1", "JOIN circuits AS T2", "  ON T1.circuitId = T2.circuitId",
            "WHERE T2.name ="]
    for i, l in enumerate(code):
        ax.text(0.07, 0.535 - i * 0.06, l, family=MONO, fontsize=10.5, va="center")
    ax.text(0.07, 0.535 - 4 * 0.06, "  'Barcelona-Catalunya'", family=MONO, fontsize=10.5, va="center", weight="bold")
    ax.plot([0.095, 0.385], [0.535 - 4 * 0.06 - 0.03] * 2, color=K, lw=1.2, transform=ax.transAxes)
    rbox(ax, 0.61, 0.25, 0.34, 0.40, ec=G2)
    ax.text(0.63, 0.60, "Value stored in the database", fontsize=11.5, color=G1)
    ax.text(0.63, 0.475, "circuits.name =", family=MONO, fontsize=10.5, va="center")
    ax.text(0.63, 0.39, "'Circuit de\n Barcelona-Catalunya'", family=MONO, fontsize=10.5, va="center", weight="bold")
    ax.text(0.05, 0.16, "The query runs but returns no rows, so it is scored as wrong.", fontsize=13.5, weight="bold")
    ax.text(0.05, 0.08, "All four models tested produced the same filter value.", fontsize=12.5, color=G1)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    fig.savefig(OUT + "fig1_failure_example.png", dpi=200, facecolor=W); plt.close(fig)


# 2 ------------------------------------------------------------------ method walkthrough (animated)
STAGES = ["Data", "Sample", "Question", "Prompt", "Model", "Execute", "Score", "Analyse"]


def frame(k, draw, sub=None):
    fig = plt.figure(figsize=(12, 6.2), facecolor=W)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.text(0.03, 0.93, "Evaluation pipeline", fontsize=20, weight="bold")
    for i, s in enumerate(STAGES):
        y = 0.79 - i * 0.097
        rbox(ax, 0.03, y, 0.17, 0.075, fc=K if i == k else W, ec=K if i <= k else G3, lw=1.2)
        ax.text(0.045, y + 0.0375, f"{i + 1}. {s}", fontsize=14, va="center", color=W if i == k else (K if i < k else G2))
    rbox(ax, 0.23, 0.035, 0.74, 0.84, ec=G3, lw=1.0)
    draw(ax, sub)
    return to_img(fig)


def T(ax, x, y, s, **kw):
    kw.setdefault("fontsize", 15); kw.setdefault("va", "top")
    ax.text(x, y, s, **kw)


def bars(ax, items, scale, y0=0.55):
    for i, (lab, n) in enumerate(items):
        y = y0 - i * 0.12
        ax.add_patch(Rectangle((0.27, y), 0.55 * n / scale, 0.07, fc=G3, ec=K, lw=0.8, transform=ax.transAxes))
        T(ax, 0.28 + 0.55 * n / scale, y + 0.035, f"  {lab}: {n:,}", va="center", fontsize=14)


def s_data(ax, _):
    T(ax, 0.26, 0.83, "BIRD development set", fontsize=18, weight="bold")
    T(ax, 0.26, 0.77, "1,534 natural-language questions over 11 SQLite databases, each with a\n"
      "reference SQL query, a hint (“evidence”) and a difficulty label.")
    bars(ax, [("simple", 925), ("moderate", 464), ("challenging", 145)], 925)


def s_sample(ax, _):
    T(ax, 0.26, 0.83, "Difficulty-stratified sample", fontsize=18, weight="bold")
    T(ax, 0.26, 0.77, "All challenging questions, plus 200 simple and 200 moderate (seed 13).\n"
      "Two questions whose reference query exceeds 30 s are removed.")
    bars(ax, [("simple", 200), ("moderate", 199), ("challenging", 144)], 925)
    T(ax, 0.26, 0.14, "543 questions in total, identical for every model.", fontsize=15, weight="bold")


def s_question(ax, _):
    T(ax, 0.26, 0.83, "Example: question 1307 (labelled challenging)", fontsize=18, weight="bold")
    T(ax, 0.26, 0.76, "Question", fontsize=13, color=G1, style="italic")
    T(ax, 0.26, 0.71, "“Please list the patient's ID if he or she has an abnormal level of red\n"
      "blood cell and is followed at the outpatient clinic.”")
    T(ax, 0.26, 0.52, "Hint", fontsize=13, color=G1, style="italic")
    T(ax, 0.26, 0.47, "RBC <= 3.5 or RBC >= 6.0 means an abnormal red blood cell level;\n"
      "followed at the outpatient clinic refers to Admission = '-'")
    T(ax, 0.26, 0.28, "Database: thrombosis_prediction (tables Patient, Laboratory, Examination)", fontsize=13, color=G1)


def s_prompt(ax, _):
    T(ax, 0.26, 0.83, "Zero-shot prompt (same template for all models)", fontsize=18, weight="bold")
    rbox(ax, 0.26, 0.09, 0.68, 0.68, ec=G2)
    lines = ["You are an expert SQLite analyst. Write one SQLite", "query that answers the question.", "",
             "Database schema:", "CREATE TABLE Patient (ID, SEX, Birthday, ..., Admission, ...)",
             "CREATE TABLE Laboratory (ID, Date, ..., RBC, ...)", "CREATE TABLE Examination (...)", "",
             "Hint: RBC <= 3.5 or RBC >= 6.0 means abnormal ...", "Question: Please list the patient's ID if ...", "",
             "Return only the SQL query inside a ```sql code block."]
    for i, l in enumerate(lines):
        if l:
            T(ax, 0.28, 0.745 - i * 0.052, l, family=MONO, fontsize=11.5)


SQL = ["SELECT DISTINCT P.ID", "FROM Patient P", "JOIN Laboratory L ON P.ID = L.ID",
       "WHERE (L.RBC <= 3.5 OR L.RBC >= 6.0)", "  AND P.Admission = '-';"]


def s_model(ax, sub):
    T(ax, 0.26, 0.83, "Model generates SQL", fontsize=18, weight="bold")
    T(ax, 0.26, 0.77, "Qwen2.5-Coder-7B, 4-bit, served locally with Ollama; greedy decoding,\n"
      "no examples and no retries.", fontsize=14, color=G1)
    rbox(ax, 0.26, 0.16, 0.68, 0.45, ec=G2)
    for i, l in enumerate(SQL[: (len(SQL) if sub is None else sub)]):
        T(ax, 0.28, 0.57 - i * 0.075, l, family=MONO, fontsize=14)


def s_exec(ax, sub):
    T(ax, 0.26, 0.83, "Execute both queries and compare the results", fontsize=18, weight="bold")
    T(ax, 0.30, 0.72, "predicted query", fontsize=14, style="italic")
    T(ax, 0.62, 0.72, "reference query", fontsize=14, style="italic")
    for x in (0.30, 0.62):
        for i in range(5):
            ax.add_patch(Rectangle((x, 0.62 - i * 0.06), 0.18, 0.04, fc=G3, ec=G2, lw=0.6, transform=ax.transAxes))
    T(ax, 0.53, 0.55, "=", fontsize=40, va="center")
    if sub:
        T(ax, 0.26, 0.24, "Same set of rows: the prediction is counted as correct.", fontsize=16, weight="bold")
        T(ax, 0.26, 0.17, "Different rows, an execution error or a 30 s timeout count as incorrect.", fontsize=14, color=G1)


def s_score(ax, sub):
    T(ax, 0.26, 0.83, "Execution accuracy per difficulty level", fontsize=18, weight="bold")
    T(ax, 0.26, 0.77, "Share of questions answered correctly (Qwen2.5-Coder-7B shown).", fontsize=14, color=G1)
    f = 1.0 if sub is None else sub
    for i, (lev, k, n) in enumerate([("simple", 116, 200), ("moderate", 71, 199), ("challenging", 46, 144)]):
        y = 0.58 - i * 0.14
        T(ax, 0.27, y + 0.035, lev, va="center")
        ax.add_patch(Rectangle((0.42, y), 0.32, 0.07, fc=W, ec=K, lw=0.8, transform=ax.transAxes))
        ax.add_patch(Rectangle((0.42, y), 0.32 * k / n * f, 0.07, fc=G1, ec=K, lw=0.8, transform=ax.transAxes))
        T(ax, 0.76, y + 0.035, f"{round(k * f)}/{n}" + (f" = {100 * k / n:.1f}%" if f >= 1 else ""), va="center", fontsize=14)
    if f >= 1:
        T(ax, 0.26, 0.15, "Repeated for Qwen2.5-Coder-3B and -14B and Llama-3.1-8B.", fontsize=14, color=G1)


def s_analyse(ax, _):
    T(ax, 0.26, 0.83, "Follow-up analyses", fontsize=18, weight="bold")
    items = ["Re-run without the hint (Qwen2.5-Coder-7B)",
             "Relate the label and model success to features of the reference SQL",
             "Re-score against BIRD's corrected 2025 reference answers",
             "Manual audit: 60 failures sampled, 30 labelled by two annotators"]
    for i, s in enumerate(items):
        T(ax, 0.27, 0.72 - i * 0.12, f"({chr(97 + i)})  {s}", fontsize=15)


def walkthrough():
    plan = [(0, s_data, [None], [2600]), (1, s_sample, [None], [3000]), (2, s_question, [None], [3600]),
            (3, s_prompt, [None], [3400]), (4, s_model, [0, 1, 2, 3, 4, 5], [500, 400, 400, 400, 400, 2600]),
            (5, s_exec, [0, 1], [1300, 2800]), (6, s_score, [0.0, 0.33, 0.66, 1.0], [400, 200, 200, 3400]),
            (7, s_analyse, [None], [4200])]
    frames, dur = [], []
    for k, fn, subs, ds in plan:
        for s, d in zip(subs, ds):
            frames.append(frame(k, fn, s)); dur.append(d)
    q = frames
    q[0].save(OUT + "fig2_pipeline.gif", save_all=True, append_images=q[1:], duration=dur, loop=0, optimize=True)


# 3 ------------------------------------------------------------------ accuracy by level
def accuracy():
    fig, ax = plt.subplots(figsize=(8, 4.8), facecolor=W)
    fig.subplots_adjust(left=0.10, right=0.74, top=0.96, bottom=0.18)
    x = np.arange(3)
    for m, y in ACC.items():
        ax.plot(x, y, lw=1.6, ms=6, mfc=W, **STYLE[m], label=m)
        ax.text(2.08, y[2], f"{m}", fontsize=11.5, va="center")
    off = {("Llama-3.1-8B", 0): (-0.07, -2.6, "right"), ("Qwen2.5-Coder-3B", 0): (-0.07, 1.2, "right"),
           ("Llama-3.1-8B", 1): (0.05, -2.6, "left")}
    for m in ACC:
        off[(m, 2)] = (-0.05, 1.3, "right")
    for m, y in ACC.items():
        for xi in range(3):
            dx, dy, ha = off.get((m, xi), (0.05, 1.3, "left"))
            ax.text(xi + dx, y[xi] + dy, f"{y[xi]:.1f}", fontsize=10, ha=ha, va="bottom" if dy > 0 else "top")
    ax.set_xticks(x, [f"{l}\n($n$ = {N[l]})" for l in LEVELS])
    ax.set_xlim(-0.3, 2.05); ax.set_ylim(0, 72)
    ax.set_ylabel("Execution accuracy (%)")
    ax.set_xlabel("BIRD difficulty label")
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(True, color=G3, lw=0.6); ax.set_axisbelow(True)
    fig.savefig(OUT + "fig3_accuracy_by_level.png", dpi=200, facecolor=W); plt.close(fig)


# 4 ------------------------------------------------------------------ label correlates
def label():
    rows = [("Hint length (words)", 0.63, "t"), ("Reference SQL length (words)", 0.62, "s"),
            ("Comparisons in SQL", 0.49, "s"), ("Question length (words)", 0.41, "t"), ("Joins in SQL", 0.33, "s"),
            ("Aggregates in SQL", 0.22, "s"), ("GROUP BY in SQL", 0.13, "s"), ("Nested subqueries", 0.13, "s")][::-1]
    fig, ax = plt.subplots(figsize=(8, 4.4), facecolor=W)
    fig.subplots_adjust(left=0.34, right=0.95, top=0.95, bottom=0.14)
    y = np.arange(len(rows))
    ax.barh(y, [v for _, v, _ in rows], height=0.6, color=[W if k == "t" else G2 for *_, k in rows], ec=K, lw=0.8,
            hatch=None)
    for yi, (_, v, k) in zip(y, rows):
        ax.text(v + 0.01, yi, f"{v:.2f}", va="center", fontsize=11.5)
    ax.set_yticks(y, [n for n, _, _ in rows])
    ax.set_xlim(0, 0.72)
    ax.set_xlabel("Spearman correlation with the difficulty label (all 1,534 dev questions)")
    ax.spines[["top", "right"]].set_visible(False)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(fc=W, ec=K, label="property of the question / hint"),
                       Patch(fc=G2, ec=K, label="property of the reference SQL")],
              frameon=False, loc="lower right", fontsize=11.5)
    fig.savefig(OUT + "fig4_label_correlates.png", dpi=200, facecolor=W); plt.close(fig)


# 5 ------------------------------------------------------------------ worked example 1307
def worked():
    fig = plt.figure(figsize=(8, 5.6), facecolor=W)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.text(0.04, 0.95, "Question 1307 (labelled challenging): three outputs", fontsize=14.5, weight="bold", va="top")
    ax.text(0.04, 0.885, "Hint: abnormal means RBC <= 3.5 or RBC >= 6.0; outpatient means Admission = '-'",
            fontsize=11.5, color=G1, va="top", style="italic")
    cards = [("Qwen2.5-Coder-7B, with hint", "correct",
              ["SELECT DISTINCT P.ID FROM Patient P", "JOIN Laboratory L ON P.ID = L.ID",
               "WHERE (L.RBC <= 3.5 OR L.RBC >= 6.0)", "  AND P.Admission = '-';"],
              "Returns the same rows as the reference query."),
             ("Qwen2.5-Coder-7B, hint removed", "incorrect",
              ["... WHERE L.RBC IS NOT NULL AND L.RBC < 3.5", "  OR L.RBC > 5.5", "  AND P.Admission = 'Outpatient';"],
              "Guesses the thresholds and the stored value for outpatients."),
             ("Qwen2.5-Coder-3B, with hint", "error",
              ["SELECT ID FROM Patient", "WHERE Admission = '-'", "  AND (RBC <= 3.5 OR RBC >= 6.0);"],
              "no such column: RBC (the column is in Laboratory)")]
    for (title, verdict, code, note), y in zip(cards, [0.565, 0.31, 0.055]):
        rbox(ax, 0.04, y, 0.92, 0.225, ec=K if verdict == "correct" else G2, lw=1.4 if verdict == "correct" else 0.9)
        ax.text(0.06, y + 0.19, title, fontsize=12.5, weight="bold", va="center")
        ax.text(0.94, y + 0.19, verdict.upper(), fontsize=11.5, weight="bold", va="center", ha="right")
        for i, l in enumerate(code):
            ax.text(0.06, y + 0.14 - i * 0.034, l, family=MONO, fontsize=9.5, va="center")
        ax.text(0.94, y + 0.03, note, fontsize=11, color=G1, ha="right", va="center", style="italic")
    fig.savefig(OUT + "fig5_worked_example.png", dpi=200, facecolor=W); plt.close(fig)


if __name__ == "__main__":
    hero(); walkthrough(); accuracy(); label(); worked()
    print("ok")
