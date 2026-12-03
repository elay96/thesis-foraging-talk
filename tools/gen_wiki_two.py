#!/usr/bin/env python3
"""
Two sessions, drawn large: P55 who stayed, P194 who kept moving.

Page 0 is the stretch between the start of the trial and the first article the
participant opened: reading the question and running the first search. Drawing
it makes every row begin flush at x = 0, so the ten participants start together.

Reads the analysis engine's cleaned Game.csv. Writes a jpg. Changes nothing.
"""
import sys, pathlib
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

CSV = sys.argv[1] if len(sys.argv) > 1 else "Game.csv"
OUT = sys.argv[2] if len(sys.argv) > 2 else "assets/gen/wiki_timeline.jpg"
PIDS = [55, 194]   # the stayer and the mover, side by side
MINI = len(sys.argv) > 3 and sys.argv[3] == "mini"

PAL = ["#6FB4EE", "#8BD49B", "#F7C46C", "#B98BE0", "#F08A82", "#7FD6CB",
       "#A8A8A8", "#C9B38A", "#9AA8D8", "#E79FC4"]
ZERO = "#D5DBE0"          # page 0: the question and the first search
INK  = "#13171A"

df = pd.read_csv(CSV)
df["Time"] = pd.to_datetime(df["Time"], utc=True)
real = df[df["IsPractice"] != 1].copy()

rows = []
for pid in sorted(real["ID"].unique()):
    for ti in sorted(real[real["ID"] == pid]["TrialIndex"].unique()):
        t = real[(real["ID"] == pid) & (real["TrialIndex"] == ti)].sort_values("Time")
        starts, ends = t[t["Action"] == "task_start"]["Time"], t[t["Action"] == "task_end"]["Time"]
        if len(ends) == 0:
            continue
        t0 = starts.iloc[0] if len(starts) else t["Time"].iloc[0]
        t_end = ends.iloc[0]
        arts = t[t["Action"] == "article_open"].sort_values("Time")
        if len(arts) == 0:
            continue
        visits, seen = [], {}
        for i in range(len(arts)):
            o = arts.iloc[i]["Time"]
            c = arts.iloc[i + 1]["Time"] if i + 1 < len(arts) else t_end
            slug = str(arts.iloc[i].get("ArticleSlug", i))
            seen.setdefault(slug, len(seen))      # one colour per page, reused on a revisit
            visits.append(((o - t0).total_seconds(), (c - t0).total_seconds(), seen[slug]))
        rows.append({"pid": pid, "trial": ti,
                     "domain": str(t.iloc[0].get("Domain", "")),
                     "first": visits[0][0], "visits": visits})

rows = [r for r in rows if r["visits"]]
# keep participants who did both questions, then take an even spread of
# page counts so the picture shows stayers and movers, not ten of one kind
pids_seen = [p for p in PIDS if any(r["pid"] == p for r in rows)]

fig, ax = plt.subplots(figsize=(15.0, 4.2) if MINI else (15.0, 5.2), dpi=200)
fig.patch.set_facecolor("#F4F6F8"); ax.set_facecolor("#F4F6F8")

H, GAP, BLOCK = 0.86, 0.20, 2.45
y, yticks, ylabels = 0.0, [], []
for pid in pids_seen:
    mine = [r for r in rows if r["pid"] == pid][:2]
    y0 = y
    for r in mine:
        # page 0: start of trial to the first article
        ax.barh(y, r["first"], left=0, height=H, color=ZERO, edgecolor="none")
        if r["first"] > 9:
            ax.text(r["first"] / 2, y, "0", ha="center", va="center",
                    fontsize=15, color="#5B646C")
        for k, (s, e, ci) in enumerate(r["visits"]):
            ax.barh(y, e - s, left=s, height=H, color=PAL[ci % len(PAL)], edgecolor="none")
            if e - s > 14:
                ax.text((s + e) / 2, y, str(k + 1), ha="center", va="center",
                        fontsize=15, color="#FFFFFF")
        end = r["visits"][-1][1]
        if not MINI:
            ax.text(end + 10, y, "%s  \u00b7  %d page%s" % (r["domain"][:6], len(r["visits"]), "" if len(r["visits"])==1 else "s"),
                    ha="left", va="center", fontsize=14, color="#5B646C")
        y -= H + GAP
    yticks.append((y0 + y + H + GAP) / 2); ylabels.append("P%d" % pid)
    y -= BLOCK - (H + GAP) * len(mine)

ax.set_yticks(yticks); ax.set_yticklabels(ylabels, fontsize=24, fontweight="bold", color=INK)
ax.set_xlabel("" if MINI else "Time within trial (seconds)", fontsize=17, color=INK)
ax.tick_params(axis="x", labelsize=15, colors="#5B646C")
ax.set_xlim(-6, 650 if MINI else 712); ax.set_ylim(y + 0.70, 1.00)
# a rule between the two participants, so the two runs do not read as one block
if len(yticks) == 2:
    ax.axhline((yticks[0] + yticks[1]) / 2, color="#A9B5A6", lw=2.0, ls=(0, (7, 6)), zorder=4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#C3CBD3"); ax.spines["bottom"].set_color("#C3CBD3")
ax.axvline(0, color="#8E979F", lw=1.1, zorder=5)
if not MINI: ax.legend(handles=[Patch(facecolor=ZERO,
                         label="page 0: reading the question and the first search"
                               "   \u00b7   one colour per page, reused on a revisit")],
          loc="lower left", bbox_to_anchor=(0.0, 1.0), frameon=False,
          fontsize=14, labelcolor="#5B646C", handlelength=1.4)
plt.tight_layout()
pathlib.Path(OUT).parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, pil_kwargs={"quality": 92}, facecolor="#F4F6F8")
print("wrote", OUT, "rows", len(rows))
