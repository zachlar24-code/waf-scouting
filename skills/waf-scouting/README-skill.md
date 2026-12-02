# waf-scouting

A skill that teaches Claude and ChatGPT to build basketball scouting reports in the WAF Basketball Analytics format from Synergy exports, box scores or any stat sheet.

```
waf-scouting/
  SKILL.md                 the instructions the AI follows
  templates/               scouting report, game plan, player card, game-day sheet
  reference/               metric formulas, how to export from Synergy
  scripts/synergy_summary.py   turns Synergy / box score CSVs into report numbers (Python 3, no installs)
  examples/                made-up practice data (no Synergy login needed)
  chatgpt/GPT-instructions.md  for ChatGPT plans without Skills
```

## Install

| Where | How |
|---|---|
| **Claude Code** (terminal) | Copy the `waf-scouting` folder (or see the repo README for one-command installs) to `~/.claude/skills/` (Windows: `C:\Users\<you>\.claude\skills\`). Use it with `/waf-scouting` or just ask for a scouting report. |
| **claude.ai** (web / desktop) | Customize > Skills > + > Create skill > Upload a skill, and upload `waf-scouting.zip` (the zip must contain the `waf-scouting` folder). Code execution must be on. |
| **Codex CLI** (ChatGPT in the terminal) | Copy the `waf-scouting` folder (or see the repo README for one-command installs) to `~/.agents/skills/` (Windows: `C:\Users\<you>\.agents\skills\`). Use it with `$waf-scouting` or `/skills`, or just ask. |
| **ChatGPT Business / Enterprise / Edu** | Skills > Create > Upload from your computer, and upload `waf-scouting.zip`. |
| **ChatGPT Free / Plus / Pro** | Follow `chatgpt/GPT-instructions.md` (a Project or a custom GPT). |

## Try it
```
python scripts/synergy_summary.py examples/riverside_offense_playtypes.csv examples/riverside_players.csv --boxscore examples/riverside_box.csv
```
Then: "Build a full scouting report on Riverside from the files in examples/ using the waf-scouting skill."

Everything in `examples/` is made up. Keep real Synergy data inside your team or club.
