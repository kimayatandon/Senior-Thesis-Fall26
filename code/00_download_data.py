"""
00 · Download the StatsBomb open data used in the thesis.

Saves, inside DATA (default: ../data):
  all_matches.csv            one row per match (competition_id, season_id, home_team_gender, ...)
  sb_events/<comp>_<season>.parquet   events for each competition-season, with x/y columns

Usage:
  pip install statsbombpy pandas pyarrow
  python 00_download_data.py                 # the 23 competition-seasons used in the thesis
  python 00_download_data.py --limit 2       # quick test: 2 matches per competition-season
Downloading everything takes a while (about 3,200 matches).
"""
import argparse, os, warnings
import pandas as pd
from statsbombpy import sb

warnings.filterwarnings("ignore")

USED = {(2, 27), (11, 27), (12, 27), (7, 27), (37, 4), (37, 42), (37, 90), (37, 281), (182, 281),
        (135, 281), (131, 281), (49, 107), (1238, 108),                       # leagues
        (43, 3), (43, 106), (72, 30), (72, 107), (55, 43), (55, 282), (53, 106), (53, 315),
        (223, 282), (1267, 107)}                                              # tournaments

KEEP = ["id", "match_id", "index", "period", "minute", "second", "timestamp", "possession",
        "possession_team", "team", "type", "play_pattern", "under_pressure",
        "pass_outcome", "pass_type"]


def split_xy(ev, col, prefix):
    """Turn a [x, y] list column into two numeric columns."""
    xy = ev[col].apply(lambda v: v if isinstance(v, (list, tuple)) and len(v) >= 2 else [None, None])
    ev[f"{prefix}x"] = pd.to_numeric(xy.str[0], errors="coerce")
    ev[f"{prefix}y"] = pd.to_numeric(xy.str[1], errors="coerce")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.environ.get("THESIS_DATA", "../data"))
    ap.add_argument("--limit", type=int, default=None, help="matches per competition-season (for testing)")
    args = ap.parse_args()
    ev_dir = os.path.join(args.data, "sb_events")
    os.makedirs(ev_dir, exist_ok=True)

    all_matches = []
    for comp, season in sorted(USED):
        out = os.path.join(ev_dir, f"{comp}_{season}.parquet")
        m = sb.matches(competition_id=comp, season_id=season)
        m["competition_id"], m["season_id"] = comp, season
        all_matches.append(m)
        if os.path.exists(out):
            print(f"{comp}_{season}: already saved"); continue
        ids = m.match_id.tolist()[: args.limit]
        frames = []
        for i, mid in enumerate(ids, 1):
            ev = sb.events(match_id=int(mid))
            for col, prefix in [("location", ""), ("pass_end_location", "pass_end_"),
                                ("carry_end_location", "carry_end_")]:
                if col not in ev:
                    ev[col] = None
                split_xy(ev, col, prefix)
            cols = [c for c in KEEP if c in ev] + ["x", "y", "pass_end_x", "pass_end_y",
                                                    "carry_end_x", "carry_end_y"]
            frames.append(ev[cols])
            print(f"{comp}_{season}: {i}/{len(ids)} matches", end="\r")
        pd.concat(frames, ignore_index=True).to_parquet(out, index=False)
        print(f"\n{comp}_{season}: saved {len(ids)} matches")

    pd.concat(all_matches, ignore_index=True).to_csv(os.path.join(args.data, "all_matches.csv"), index=False)
    print("Saved all_matches.csv")


if __name__ == "__main__":
    main()
