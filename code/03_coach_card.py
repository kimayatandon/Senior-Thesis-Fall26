# Coach card: where a forward pass is worth the risk (Figure 7)
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.patches import Rectangle, Patch

cmap = LinearSegmentedColormap.from_list("bo", ["#FF800E", "white", "#006BA4"])
norm = TwoSlopeNorm(vmin=-65, vcenter=0, vmax=50)

# Zone rectangles on a 120 x 80 pitch: (x0, x1, y0, y1)
CARD_ZONES = {"Own box": [(0, 18, 18, 62)], "Def. third centre": [(18, 40, 18, 62)],
         "Def. third wide": [(0, 40, 0, 18), (0, 40, 62, 80)], "Middle third": [(40, 80, 0, 80)],
         "Final third wide": [(80, 120, 0, 18), (80, 120, 62, 80)],
         "Final third centre": [(80, 102, 18, 62)], "Opponent box": [(102, 120, 18, 62)]}

# Results per zone: (D %, p* %, gap, verdict, note)
CARD_DATA = {
 "Not pressed": {"Own box": (65.5, 19.5, 46.1, "go", ""), "Def. third centre": (77.9, 41.3, 36.6, "go", ""),
                 "Def. third wide": (60.7, 25.7, 35.0, "go", ""), "Middle third": (71.2, 23.3, 48.0, "go", ""),
                 "Final third wide": (54.9, 48.8, 6.1, "call", ""), "Final third centre": (65.5, 57.1, 8.4, "call", "short\nonly"),
                 "Opponent box": (35.7, 79.2, -43.5, "keep", "")},
 "Under pressure": {"Own box": (48.0, 0.0, 48.0, "go", "long\nonly"), "Def. third centre": (59.4, 23.8, 35.6, "go", ""),
                    "Def. third wide": (48.9, 12.1, 36.8, "go", ""), "Middle third": (55.4, 21.4, 34.0, "go", ""),
                    "Final third wide": (51.8, 48.5, 3.3, "call", ""), "Final third centre": (55.7, 55.8, -0.1, "call", "short\nonly"),
                    "Opponent box": (25.6, 87.3, -61.6, "keep", "")}}
LABEL = {"go": "GO", "call": "ONLY IF ON", "keep": "KEEP IT"}
HATCH = {"call": "///", "keep": ".."}
SHORT = {"go": "GO", "call": "ONLY\nIF ON", "keep": "KEEP\nIT"}

def draw(ax, title, d):
    for zone, rects in CARD_ZONES.items():
        D, p, gap, v, note = d[zone]
        for x0, x1, y0, y1 in rects:
            ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=cmap(norm(gap)), edgecolor="white", lw=2))
            if v in HATCH:
                ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, hatch=HATCH[v], edgecolor="0.4", lw=0))
            if x1 - x0 < 25:
                txt = f"{SHORT[v]}\n{round(p/10)}/10\n→ {round(D/10)}/10"
            else:
                txt = f"{LABEL[v]}\n{round(p/10)}/10 → {round(D/10)}/10"
            if note and y1 - y0 > 30:
                txt += "\n" + note
            ax.text((x0 + x1) / 2, (y0 + y1) / 2, txt, ha="center", va="center", fontsize=10, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.85))
    ax.plot([0, 0, 120, 120, 0], [0, 80, 80, 0, 0], color="black", lw=1.2)
    for a, b in [(0, 18), (120, 102)]:
        ax.plot([a, b, b, a], [18, 18, 62, 62], color="black", lw=1.2)
    ax.annotate("", xy=(95, -4), xytext=(25, -4), arrowprops=dict(arrowstyle="-|>", lw=1.2))
    ax.text(60, -8, "attacking direction", ha="center", fontsize=10)
    ax.set_xlim(-1, 121); ax.set_ylim(-10, 81); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=15, fontweight="bold")

fig = plt.figure(figsize=(16, 9))
axes = [fig.add_axes([0.03, 0.505, 0.5, 0.455], anchor="W"), fig.add_axes([0.03, 0.015, 0.5, 0.455], anchor="W")]
for ax, key in zip(axes, CARD_DATA):
    draw(ax, key, CARD_DATA[key])
fig.text(0.44, 0.84, "Forward or safe?", fontsize=34, fontweight="bold")
fig.text(0.44, 0.785, "When a forward pass is worth the risk", fontsize=18, color="0.3")
fig.legend(handles=[Patch(facecolor=cmap(norm(40)), label="GO: play forward"),
                    Patch(facecolor="white", edgecolor="0.4", hatch="///", label="ONLY IF ON: close call"),
                    Patch(facecolor=cmap(norm(-55)), edgecolor="0.4", hatch="..", label="KEEP IT: recycle the ball")],
           loc="upper left", bbox_to_anchor=(0.435, 0.73), frameon=False, fontsize=14,
           handlelength=2.5, handleheight=1.6, labelspacing=0.9)
fig.text(0.44, 0.50, "X/10 → Y/10 = success needed to break even → success achieved\nDarker shade = clearer call",
         fontsize=12, color="0.3", va="top", linespacing=1.5)
fig.text(0.44, 0.34, "KEY RULES", fontsize=16, fontweight="bold")
rules = ["1. Own half & midfield: play forward.", "2. Pressed near own box: go long.",
         "3. Final third: only if it's on; short into feet centrally.", "4. Their box: keep it, cut back."]
fig.text(0.44, 0.30, "\n".join(rules), fontsize=15, va="top", linespacing=1.9)
fig.text(0.44, 0.04, "3,220 matches · 2.4M passes · StatsBomb open data", fontsize=10, color="0.45")
fig.savefig("../figures/fig7_coach_card.png", dpi=200, facecolor="white")
plt.show()
