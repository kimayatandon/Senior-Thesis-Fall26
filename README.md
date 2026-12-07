# Bend It Like Beckham?
### A Break-Even Approach to Modeling the Risk of Forward Passes Under Pressure in Soccer

**Kimaya Tandon** · Senior Thesis, Mathematical Sciences · Claremont McKenna College · Fall 2026
Advisor: Professor Michael Izbicki

**[Read the full thesis (PDF)](report/KimayaTandon_SeniorThesis.pdf)**

![Coach card](figures/fig7_coach_card.png)
<sub>**The output of this project:** a one-page coach card showing, for every area of the pitch, whether a forward pass is worth the risk. X/10 → Y/10 is the success rate a forward pass *needs* → the success rate it *actually achieves*.</sub>

---

## The question

Every time a player receives the ball, they face a simple choice: **risk a forward pass or play it safe?**
Most analytics models value passes *after* they happen. This project builds a **rule for deciding before** them:

> **A forward pass is worth it when it succeeds more often than the break-even rate p\*.**

The rule is built for **7 zones of the pitch**, **with and without pressure**, using only **free, public event data**, so any club at any level can reproduce it.

## Key findings

| Area of the pitch | Verdict | Needs → Works (not pressed) | Needs → Works (pressed) |
|---|---|---|---|
| Own half & midfield | **Go forward** | 20–41% → 61–78% | 0–24% → 48–59% |
| Final third | **Judgement call** | 49–57% → 55–66% | 49–56% → 52–56% |
| Opponent's box | **Keep it** | 79% → 36% | 87% → 26% |

- **Pressure** lowers forward-pass success from **68.6% to 53.6%**, but rarely changes the verdict.
- **Pressed next to your own box:** go **long**, not short (short passes fall below the bar).
- **Central final third:** **short** passes into feet beat hopeful long balls.
- The pattern is almost identical for **men's and women's** soccer (r = 0.97) and **leagues vs tournaments** (r = 0.98).
- **9 of 14** verdicts survive every robustness check.

## Method in one minute

Each pass is scored by what happens in the next **15 seconds**:

$$N = \mathbf{1}\{\text{we shoot}\} - \mathbf{1}\{\text{they shoot}\}$$

Averaging N within each zone and pressure situation gives three values:

| Symbol | Meaning |
|---|---|
| **A** | reward of a forward pass that is completed |
| **B** | cost of a forward pass that fails |
| **C** | value of playing it safe |
| **D** | how often forward passes are actually completed |

Setting the value of going forward equal to the value of playing safe gives the **break-even bar**:

$$D\,A - (1-D)\,B = C \quad\Longrightarrow\quad p^* = \frac{B + C}{A + B}, \qquad \text{gap} = D - p^*$$

A positive gap means **go forward**; a negative gap means **keep the ball**. Uncertainty comes from **200 bootstrap resamples** of whole matches.

**Key assumption (ρ = 1).** In the same zone and under the same pressure, a player's decision to go forward does not depend on whether the pass would succeed:
$\Pr(H=1 \mid S=1, s) = \Pr(H=1 \mid s)$. In plain words: *players don't systematically pick their moments.* The own-half verdicts hold unless players are about **twice** as likely to go forward when the pass is on (ρ ≈ 1.9–2.6); the final-third verdicts are sensitive (ρ ≈ 1.12), which is why they are treated as judgement calls. Full derivation: Appendix A of the [thesis](report/KimayaTandon_SeniorThesis.pdf).

## Results in pictures

### Figure 1 · The seven pitch zones
![Pitch zones](figures/fig1_pitch_zones.png)
The pitch (120 × 80) split into 7 zones. The team on the ball always attacks left → right. Each zone is analyzed with and without pressure, giving **14 situations**. → [`fig1_pitch_zones.png`](figures/fig1_pitch_zones.png)

### Figure 2 · How often do forward passes work? (SQ1)
![SQ1](figures/fig2_sq1_success_rate.png)
Share of forward passes completed in each zone. Pressure lowers success everywhere, most near a team's own goal (−17.5 points in the own box, −18.5 in the central defensive third). → [`fig2_sq1_success_rate.png`](figures/fig2_sq1_success_rate.png)

### Figure 3 · What does each choice lead to? (SQ2)
![SQ2](figures/fig3_sq2_value_and_turnover_danger.png)
**Left:** average shot score after a completed forward pass (A), a failed one (B, cost) and a safe pass (C). The reward rises sharply near the opponent's goal. **Right:** turnover danger, the share of lost balls followed by an opponent shot within 15 s: **44.8%** in your own box vs **1.1%** in theirs. → [`fig3_sq2_value_and_turnover_danger.png`](figures/fig3_sq2_value_and_turnover_danger.png)

### Figure 4 · Does the rule hold everywhere? (SQ3)
![SQ3](figures/fig4_sq3_groups.png)
Each point is one of the 14 situations; points on the dashed line mean both groups agree exactly. Success rates: r = 0.97 (men vs women), 0.98 (leagues vs tournaments). Break-even bar: r = 0.90 and 0.91. → [`fig4_sq3_groups.png`](figures/fig4_sq3_groups.png)

### Figure 5 · When is a forward pass worth it? (Main question)
| Not pressed | Under pressure |
|---|---|
| ![Main not pressed](figures/fig5a_main_not_pressed.png) | ![Main pressed](figures/fig5b_main_pressed.png) |

The bar (|) is the success rate a forward pass **needs**; the dot is how often it **actually works**. Blue = go forward, orange = keep the ball. → [`fig5a`](figures/fig5a_main_not_pressed.png) · [`fig5b`](figures/fig5b_main_pressed.png)

### Figure 6 · Robustness checks
| Not pressed | Under pressure |
|---|---|
| ![Robust not pressed](figures/fig6a_robustness_not_pressed.png) | ![Robust pressed](figures/fig6b_robustness_pressed.png) |

Dot = main result; grey bar = range across all checks (10/15/30 s windows, shot weights +2/−1 and +1/−2, short vs long passes). Bars that don't cross zero are robust. → [`fig6a`](figures/fig6a_robustness_not_pressed.png) · [`fig6b`](figures/fig6b_robustness_pressed.png)

### Figure 7 · Coach card
The one-page summary at the top of this page, made for coaches and shareable on a phone. → [`fig7_coach_card.png`](figures/fig7_coach_card.png)

## Tables

| Table | What it shows |
|---|---|
| [Table 1](tables/table1_sq3_correlations.png) | Correlations between groups (SQ3) |
| [Table 2](tables/table2_main_verdicts.png) | Success needed (p\*) vs achieved (D), gap, 95% range and verdict for all 14 situations |
| [Table B1](tables/tableB1_variables.png) | All variables and their whole-pitch values |
| [Table B2](tables/tableB2_assumptions.png) | Assumptions, in math and plain English |
| [Table B3](tables/tableB3_preset_choices.png) | Preset choices and what was also tested |
| [Table D1](tables/tableD1_robustness.png) | Full robustness results |
| [LaTeX source](tables/tables_latex_source.tex) | Source for all tables |

![Table 2](tables/table2_main_verdicts.png)

## Data

| | |
|---|---|
| Source | [Hudl StatsBomb Open Data](https://github.com/statsbomb/open-data) (free event data) |
| Matches | **3,220**: 2,728 league + 492 tournament · 1,946 men's + 1,274 women's |
| Passes | **2,387,393** open-play passes, of which **855,446** go forward |
| Leagues | Premier League, La Liga, Serie A, Ligue 1, WSL, NWSL and more |
| Tournaments | Men's & Women's World Cups and Euros, Copa América, AFCON |

The raw data is **not** stored in this repo. See [`data/README.md`](data/README.md) to download it.

## Repository structure

```
├── README.md
├── report/
│   └── KimayaTandon_SeniorThesis.pdf   full thesis
├── code/
│   ├── 00_download_data.py             downloads the StatsBomb open data
│   ├── 01_prepare_data.ipynb           builds passes_scored.parquet + turnovers.parquet
│   ├── 02_analysis.ipynb               every number, table and figure in Section VI
│   └── 03_coach_card.py                Figure 7 coach card
├── figures/                            all thesis figures (PNG)
├── tables/                             all thesis tables (PNG + LaTeX source)
├── data/README.md                      how to get the data
└── requirements.txt
```

## Reproduce it

```bash
git clone <this-repo-url> && cd <repo-name>
pip install -r requirements.txt

cd code
python 00_download_data.py            # ~3,200 matches; add --limit 2 for a quick test
jupyter notebook 01_prepare_data.ipynb # run once
jupyter notebook 02_analysis.ipynb     # results, tables, figures
python 03_coach_card.py                # coach card → figures/fig7_coach_card.png
```

The notebooks also run in **Google Colab**: they mount Google Drive automatically and read from `MyDrive/thesis_data`. Locally they read from `data/` (or from the `THESIS_DATA` environment variable).

## Limitations

- **ρ = 1 assumption:** players probably go forward more often when the pass is on, so true success rates may be lower; final-third verdicts are sensitive to this.
- **Simple outcome:** shots are not weighted by xG, and a fixed 15 s window is used.
- **Open data is not a random sample** of soccer; pressure is a yes/no tag.
- **No tracking data:** the model can't see the space around each pass.
- **League averages:** a specific team should re-estimate the bar with its own data.

## Acknowledgements

Thanks to **Professor Michael Izbicki** for his guidance, and to **Stephen Russell** (Data Scientist, Manchester United) for professional advice. Data provided by **Hudl StatsBomb**.

## Citation

```
Tandon, Kimaya. "Bend It Like Beckham? A Break-Even Approach to Modeling the Risk of
Forward Passes Under Pressure in Soccer." Senior Thesis, Claremont McKenna College, 2026.
```
