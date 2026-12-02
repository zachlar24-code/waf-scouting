#!/usr/bin/env python3
"""WAF scouting: summarize Synergy play-type exports and box scores into the numbers the report templates need.

Usage:
  python synergy_summary.py PLAYTYPES.csv [more.csv ...] [--boxscore BOX.csv] [--min-team 25] [--min-player 15]

- Play-type CSV (team or player export): prints play types sorted by frequency with PPP, percentile and a read
  (strength / weakness / normal) and flags small samples. If the file has a Player column, prints each player's
  top play types.
- Box score CSV (--boxscore): one row per team per game (or season totals) with a Team column and the usual
  columns (FGM FGA 3PM FTM FTA OREB DREB TO PTS). Prints possessions, ratings and the four factors per team.
Column names are matched loosely, so most Synergy / Hudl / spreadsheet exports work without editing.
Only uses the Python standard library.
"""
import argparse, csv, io, re, sys
from collections import defaultdict


def read_rows(path):
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        text = f.read()
    try:
        dialect = csv.Sniffer().sniff(text[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    rows = list(csv.DictReader(io.StringIO(text), dialect=dialect))
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in rows]


def norm(s):
    return re.sub(r"[^a-z0-9%]", "", s.lower())


def find(cols, *keys, exclude=()):
    """first column whose normalized name contains any key (checked in key order)"""
    n = {c: norm(c) for c in cols}
    for k in keys:
        for c, nc in n.items():
            if k in nc and not any(x in nc for x in exclude):
                return c
    return None


def num(v):
    if v is None:
        return None
    v = str(v).replace(",", "").replace("%", "").strip()
    try:
        return float(v)
    except ValueError:
        return None


def pct_value(v):
    """accept 0.42, 42 or 42% and return 0-100"""
    x = num(v)
    if x is None:
        return None
    return x * 100 if 0 <= x <= 1 else x


def play_types(path, min_team, min_player):
    rows = read_rows(path)
    if not rows:
        print(f"## {path}\n\nNo rows found.\n")
        return
    cols = list(rows[0].keys())
    c_type = find(cols, "playtype", "play", "type", "situation")
    c_player = find(cols, "player", "name", exclude=("team",))
    c_poss = find(cols, "poss", exclude=("%", "pct", "percent", "time", "freq"))
    c_freq = find(cols, "%time", "time", "freq", "poss%", "%poss")
    c_ppp = find(cols, "ppp", "pointsperposs")
    c_pctl = find(cols, "percentile", "pctl", "rank")
    c_pts = find(cols, "points", "pts", exclude=("ppp",))
    c_to = find(cols, "%to", "to%", "tov")
    if not c_type:
        print(f"## {path}\n\nCouldn't find a play-type column. Columns: {', '.join(cols)}\n")
        return

    def stat(r):
        poss = num(r.get(c_poss)) if c_poss else None
        ppp = num(r.get(c_ppp)) if c_ppp else None
        if ppp is None and poss and c_pts:
            pts = num(r.get(c_pts))
            ppp = pts / poss if pts is not None and poss else None
        return {
            "type": r.get(c_type, ""),
            "poss": poss,
            "freq": pct_value(r.get(c_freq)) if c_freq else None,
            "ppp": ppp,
            "pctl": pct_value(r.get(c_pctl)) if c_pctl and "rank" not in norm(c_pctl) else None,
            "rank": num(r.get(c_pctl)) if c_pctl and "rank" in norm(c_pctl) else None,
            "to": pct_value(r.get(c_to)) if c_to else None,
        }

    def read(s, floor):
        if s["poss"] is not None and s["poss"] < floor:
            return "small sample"
        p = s["pctl"]
        if p is None:
            return ""
        return "strength - take it away" if p >= 80 else "weakness - force them into it" if p <= 20 else "normal"

    def table(items, floor):
        total = sum(s["poss"] for s in items if s["poss"]) or None
        for s in items:
            if s["freq"] is None and s["poss"] and total:
                s["freq"] = 100 * s["poss"] / total
        items = sorted(items, key=lambda s: -(s["freq"] or s["poss"] or 0))
        out = ["| Play type | Poss | % of poss | PPP | Pctl | TO% | Read |", "|---|---|---|---|---|---|---|"]
        for s in items:
            if not s["type"] or s["type"].lower() in ("total", "overall", "all"):
                continue
            f = lambda v, d=1: "" if v is None else f"{v:.{d}f}"
            pc = f(s["pctl"], 0) if s["pctl"] is not None else ("rank " + f(s["rank"], 0) if s["rank"] is not None else "")
            out.append(f"| {s['type']} | {f(s['poss'], 0)} | {f(s['freq'])} | {f(s['ppp'], 2)} | {pc} | {f(s['to'])} | {read(s, floor)} |")
        return "\n".join(out)

    print(f"## {path}\n")
    if c_player and len({r.get(c_player) for r in rows}) > 1:
        by = defaultdict(list)
        for r in rows:
            by[r.get(c_player)].append(stat(r))
        order = sorted(by, key=lambda p: -sum(s["poss"] or 0 for s in by[p]))
        for p in order:
            items = by[p]
            tot = sum(s["poss"] or 0 for s in items)
            top = sorted([s for s in items if s["poss"]], key=lambda s: -s["poss"])[:3]
            desc = "; ".join(f"{s['type']} {s['poss']:.0f} poss ({100*s['poss']/tot:.0f}%), {s['ppp']:.2f} PPP" if s["ppp"] is not None else f"{s['type']} {s['poss']:.0f} poss" for s in top) if tot else ""
            flag = " - small sample" if tot < min_player else ""
            print(f"- **{p}** ({tot:.0f} poss{flag}): {desc}")
        print()
    else:
        print(table([stat(r) for r in rows], min_team))
        print()


def box(path):
    rows = read_rows(path)
    if not rows:
        print("No box score rows found.")
        return
    cols = list(rows[0].keys())
    c = {
        "team": find(cols, "team", "school", "name"),
        "game": find(cols, "game", "date", "gameid", exclude=("team",)),
        "fgm": find(cols, "fgm", "fgmade", exclude=("3",)),
        "fga": find(cols, "fga", "fgatt", exclude=("3",)),
        "tpm": find(cols, "3pm", "3ptm", "3fgm", "fg3m", "3pmade"),
        "tpa": find(cols, "3pa", "3pta", "3fga", "fg3a"),
        "ftm": find(cols, "ftm", "ftmade"),
        "fta": find(cols, "fta", "ftatt"),
        "oreb": find(cols, "oreb", "orb", "offreb"),
        "dreb": find(cols, "dreb", "drb", "defreb"),
        "to": find(cols, "tov", "turnover", "to"),
        "pts": find(cols, "pts", "points"),
    }
    missing = [k for k in ("team", "fga", "fgm", "fta", "oreb", "dreb", "to", "pts") if not c[k]]
    if missing:
        print(f"Box score: couldn't find columns for {', '.join(missing)}. Columns: {', '.join(cols)}")
        return
    keys = ("fgm", "fga", "tpm", "tpa", "ftm", "fta", "oreb", "dreb", "to", "pts")

    def line(r):
        return {k: (num(r.get(c[k])) or 0) if c[k] else 0 for k in keys}

    off = defaultdict(lambda: defaultdict(float))   # what each team did
    dfn = defaultdict(lambda: defaultdict(float))   # what each team allowed (its opponents' lines)
    games = defaultdict(int)
    paired = bool(c["game"])
    if paired:
        by_game = defaultdict(list)
        for r in rows:
            if r.get(c["team"]):
                by_game[r.get(c["game"])].append(r)
        for g, rs in by_game.items():
            if len(rs) != 2:
                print(f"(game {g}: expected 2 team rows, found {len(rs)} - skipped)")
                continue
            for me, op in ((rs[0], rs[1]), (rs[1], rs[0])):
                t = me.get(c["team"])
                games[t] += 1
                for k, v in line(me).items():
                    off[t][k] += v
                for k, v in line(op).items():
                    dfn[t][k] += v
    else:
        for r in rows:
            t = r.get(c["team"])
            if t:
                games[t] += 1
                for k, v in line(r).items():
                    off[t][k] += v

    def poss(s):
        return s["fga"] - s["oreb"] + s["to"] + 0.44 * s["fta"]

    def factors(s, opp):
        p = poss(s)
        efg = (s["fgm"] + 0.5 * s["tpm"]) / s["fga"] * 100 if s["fga"] else None
        to = s["to"] / p * 100 if p else None
        orb = s["oreb"] / (s["oreb"] + opp["dreb"]) * 100 if opp and (s["oreb"] + opp["dreb"]) else None
        ftr = s["fta"] / s["fga"] if s["fga"] else None
        tpr = s["tpa"] / s["fga"] if s["fga"] and s["tpa"] else None
        rtg = s["pts"] / p * 100 if p else None
        return p, rtg, efg, to, orb, ftr, tpr

    f = lambda v, d=1: "n/a" if v is None else f"{v:.{d}f}"
    print("## Offense: four factors and ratings\n")
    print("| Team | G | Poss/G | ORtg | eFG% | TO% | OREB% | FT rate | 3PA rate |")
    print("|---|---|---|---|---|---|---|---|---|")
    for t in sorted(off, key=lambda x: -games[x]):
        p, rtg, efg, to, orb, ftr, tpr = factors(off[t], dfn.get(t) if paired else None)
        print(f"| {t} | {games[t]} | {p / games[t]:.1f} | {f(rtg)} | {f(efg)} | {f(to)} | {f(orb)} | {f(ftr, 2)} | {f(tpr, 2)} |")
    if paired:
        print("\n## Defense: what each team allowed\n")
        print("| Team | G | DRtg | Opp eFG% | Opp TO% | Opp OREB% | Opp FT rate | Opp 3PA rate |")
        print("|---|---|---|---|---|---|---|---|")
        for t in sorted(off, key=lambda x: -games[x]):
            p, rtg, efg, to, orb, ftr, tpr = factors(dfn[t], off[t])
            print(f"| {t} | {games[t]} | {f(rtg)} | {f(efg)} | {f(to)} | {f(orb)} | {f(ftr, 2)} | {f(tpr, 2)} |")
        print("\nTeams with 1 game here are opponents of the scouted team; read the scouted team's row (most games).")
    else:
        print("\nAdd a Game column (both teams' rows per game) to get OREB% and the defense table.")
    print()


def main():
    ap = argparse.ArgumentParser(description="Summarize Synergy play-type exports and box scores for a WAF scouting report.")
    ap.add_argument("playtypes", nargs="*", help="Synergy play-type CSV files (team or player)")
    ap.add_argument("--boxscore", help="box score CSV with a Team column")
    ap.add_argument("--min-team", type=float, default=25, help="flag team play types under this many possessions")
    ap.add_argument("--min-player", type=float, default=15, help="flag players under this many possessions")
    a = ap.parse_args()
    if not a.playtypes and not a.boxscore:
        ap.print_help()
        sys.exit(1)
    for p in a.playtypes:
        play_types(p, a.min_team, a.min_player)
    if a.boxscore:
        box(a.boxscore)


if __name__ == "__main__":
    main()
