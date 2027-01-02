"""Draw student_before_after.png.

The counts are the hand classification described in before_after_report.md.
The stage totals are checked against trajectories.json.
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUTCOMES = [
    ("Still in the same program", "#2a78d6", "white"),
    ("Advanced in academia (new PhD, postdoc, fellowship, faculty)", "#eb6834", "white"),
    ("Moved to industry or a startup", "#1baf7a", "#111111"),
    ("Unknown / not public", "#c3c2b7", "#111111"),
]
STAGES = [
    ("phd_student", "PhD students", [37, 10, 9, 2]),
    ("masters_student", "Master's students", [1, 5, 1, 1]),
    ("undergrad", "Undergraduates", [0, 2, 2, 1]),
]

records = json.loads((HERE / "trajectories.json").read_text(encoding="utf-8"))["records"]
for key, _, counts in STAGES:
    assert sum(counts) == sum(r["stage_2024"] == key for r in records), key
n_students = sum(sum(counts) for _, _, counts in STAGES)

fig, ax = plt.subplots(figsize=(10.5, 4.6), dpi=200, facecolor="#fcfcfb")
ax.set_facecolor("#fcfcfb")
for row, (_, _, counts) in enumerate(STAGES):
    left = 0
    for (_, color, ink), n in zip(OUTCOMES, counts):
        if n:
            ax.barh(row, n, left=left, height=0.5, color=color, edgecolor="#fcfcfb", linewidth=2)
            small = n == 1
            ax.text(left + n / 2, row + (0.4 if small else 0), n, ha="center", va="center",
                    color="#52514e" if small else ink, weight="normal" if small else "bold")
        left += n
ax.set_yticks(range(len(STAGES)), [f"{label}\n(n = {sum(c)})" for _, label, c in STAGES], fontsize=11)
ax.set_ylim(2.6, -0.35)
ax.set_xlim(0, 60)
ax.set_xlabel("Number of paper co-authors who were students in April 2024", color="#52514e")
ax.tick_params(length=0)
ax.spines[["top", "left", "right"]].set_visible(False)
ax.spines["bottom"].set_color("#c3c2b7")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for _, c, _ in OUTCOMES], [l for l, _, _ in OUTCOMES],
          frameon=False, loc="lower right", fontsize=9)
fig.text(0.03, 0.94, "AC BO Hackathon 2024 student co-authors: where are they in August 2026?",
         fontsize=13, weight="bold")
fig.text(0.03, 0.83, f"Publicly visible status of the {n_students} co-authors who were students at hackathon time "
         f"(of {len(records)} total). Based on Scholar, ORCID,\nlab pages, GitHub, and LinkedIn search snippets; "
         "2 additional student-status-ambiguous cases excluded.", fontsize=9, color="#898781")
fig.subplots_adjust(left=0.16, right=0.98, top=0.77, bottom=0.13)
fig.savefig(HERE / "student_before_after.png", facecolor=fig.get_facecolor())
