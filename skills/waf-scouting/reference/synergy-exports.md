# Getting data out of Synergy (and other sources)

Menus change between Synergy versions; if a name below doesn't match, look for the same report under a nearby tab. Always use your own team's or club's Synergy login.

## What to export
1. **Team play types, offense** for the opponent: the team page, play types / "Offense" report. Export to Excel or CSV.
2. **Team play types, defense** for the opponent (what they allow).
3. **Player play types** for the opponent's rotation (the "Players" or roster view of the same report).
4. **Box scores / season stats** if you want the four factors and ratings.
5. **Film (optional):** in the Synergy Editor desktop app, export the games you want to watch. The web player doesn't download.

Save each export with a clear name, e.g. `riverside_offense_playtypes.csv`, `riverside_players.csv`, `riverside_box.csv`, all in one folder per opponent.

## Excel instead of CSV?
In Excel: File > Save As > CSV. Or just give the .xlsx to Claude/ChatGPT; both can read it, but the script in `scripts/` needs CSV.

## No Synergy?
- **Hudl:** export box scores and stats to CSV from the team's Hudl account.
- **GameChanger / MaxPreps:** copy the stats table and paste it, or export CSV.
- **NCAA stats pages / school sites:** copy the season or box score table.

## Rules for club work
- Synergy and Hudl data are licensed to the team or school that pays for them. Use them inside that team or club only.
- Don't post Synergy numbers or exported film publicly (social media, public websites, public GitHub repos).
- For anything public (a class project, a portfolio), use public box scores or made-up practice data, like the files in `examples/`.
