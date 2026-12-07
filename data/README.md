# Data

The data is **not** stored in this repo (about 1.6 GB). It is free and public: [Hudl StatsBomb Open Data](https://github.com/statsbomb/open-data).

## Get it

```bash
cd code
python 00_download_data.py           # all 23 competition-seasons used in the thesis
python 00_download_data.py --limit 2 # quick test: 2 matches each
```

This creates:

```
data/
├── all_matches.csv          one row per match (competition, season, gender)
├── sb_events/               one .parquet of events per competition-season
└── thesis_final/            created by 01_prepare_data.ipynb
    ├── passes_scored.parquet   every open-play pass + zone, pressure, outcome, shots within 10/15/30 s
    ├── turnovers.parquet       every open-play turnover + whether the opponent shot within 15 s
    └── T_*.csv                 result tables saved by 02_analysis.ipynb
```

## Competitions used

- **Leagues (results are built on these):** Premier League, La Liga, Serie A, Ligue 1 (2015/16); Women's Super League (4 seasons); Liga F, Frauen-Bundesliga, Serie A Women (2023/24); NWSL 2023; Indian Super League 2021/22
- **Tournaments (used to check the results hold):** Men's World Cup 2018, 2022; Women's World Cup 2019, 2023; Euro 2020, 2024; Women's Euro 2022, 2025; Copa América 2024; AFCON 2023

Data © Hudl StatsBomb, used under the StatsBomb open data user agreement. Please credit StatsBomb if you use it.
