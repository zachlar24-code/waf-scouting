# Metrics the WAF reports use

## Possessions and ratings
- **Possessions** ≈ FGA − OREB + TO + 0.44 × FTA (per team, per game)
- **Pace** = possessions per game (average the two teams' estimates for one game)
- **Offensive rating** = points ÷ possessions × 100
- **Defensive rating** = points allowed ÷ possessions × 100
- **Net rating** = offensive − defensive

## Four factors (Dean Oliver)
| Factor | Formula | Rough weight in winning |
|---|---|---|
| Shooting: eFG% | (FGM + 0.5 × 3PM) ÷ FGA | about 40% |
| Turnovers: TO% | TO ÷ possessions | about 25% |
| Rebounding: OREB% | OREB ÷ (OREB + opponent DREB) | about 20% |
| Free throws: FT rate | FTA ÷ FGA (some sources use FTM ÷ FGA) | about 15% |

Compare each team's offense to the other team's defense in the same factor. A gap of about 2+ percentage points is a real edge.

## Other useful numbers
- **True shooting %** = PTS ÷ (2 × (FGA + 0.44 × FTA))
- **3PA rate** = 3PA ÷ FGA
- **Assist rate** = AST ÷ FGM
- **Usage (simple)** = player (FGA + 0.44 × FTA + TO) ÷ team (FGA + 0.44 × FTA + TO) while on the floor; with season totals only, use share of team shots as a stand-in and say so.
- **PPP (points per possession)** = points ÷ possessions for one play type (this is what Synergy reports).

## Reading Synergy play types
- **% Time / Freq** = share of the team's possessions that ended in this play type. Sort by this first: it's what they do.
- **PPP** = how well it works.
- **Percentile** (or rank) = PPP compared with every team at that level. 80th and up: strength, take it away. 20th and down: weakness, force them into it. In between: normal.
- **Small samples:** under 25 possessions for a team play type or 15 for a player, flag it.
- Common play types: Transition, Spot Up, P&R Ball Handler, P&R Roll Man, Isolation, Post-Up, Cut, Off Screen, Handoff, Putbacks (offensive rebounds), Miscellaneous.

## Typical values
Use your own league's averages whenever you have them (Synergy shows them, and so do conference stat pages). Rough men's NCAA Division I averages for reference, approximate and season-dependent:
- Pace about 68 possessions per game
- eFG% about 50%
- TO% about 18%
- OREB% about 29%
- FT rate (FTA/FGA) about 0.32
- Offensive rating about 105 points per 100 possessions

Don't apply D-I numbers to high school or other levels without saying so.
