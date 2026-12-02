# Practice data (made up)

Every team, player and number in this folder is invented, shaped like real Synergy and box score exports so you can practice without a Synergy login.

- `riverside_offense_playtypes.csv` - team play types, offense (Synergy-style columns)
- `riverside_players.csv` - player play types
- `riverside_box.csv` - five games, both teams' rows

Try:
```
python scripts/synergy_summary.py examples/riverside_offense_playtypes.csv examples/riverside_players.csv --boxscore examples/riverside_box.csv
```
Then ask Claude or ChatGPT: "Use the waf-scouting skill to build a full scouting report on Riverside from the files in examples/."
