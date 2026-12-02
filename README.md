# WAF scouting skill

A skill for Claude Code, Codex and ChatGPT that writes basketball scouting reports in the WAF Basketball Analytics format. Give it Synergy play-type exports, box scores or any stat sheet, and it builds one of four things:

- a full scouting report on an opponent
- a game plan (us vs. them)
- player cards
- a one-page game-day sheet for the bench

Every claim comes with a number from your data. It never makes up stats, players or sets, and it flags small samples.

## Install

### Claude Code: the quick way

Type this in Claude Code:

```
Install WAF's scouting skill from github.com/zachlar24-code/waf-scouting
```

### Claude Code: the commands

```
/plugin marketplace add zachlar24-code/waf-scouting
/plugin install waf-scouting@waf
```

Restart Claude Code. Then ask for a scouting report, or type `/waf-scouting:waf-scouting`.

### Any agent (Claude Code, Codex, Cursor and others)

```
npx skills add zachlar24-code/waf-scouting
```

### claude.ai and ChatGPT

1. Download `waf-scouting.zip` from the [latest release](https://github.com/zachlar24-code/waf-scouting/releases/latest).
2. **claude.ai:** turn on code execution, then go to Customize › Skills › Upload a skill and pick the zip. Don't unzip it.
3. **ChatGPT Business, Enterprise or Edu:** Skills › Create › Upload from your computer, and pick the zip.
4. **ChatGPT Free, Plus or Pro:** unzip it and follow `chatgpt/GPT-instructions.md`.

## Use it

Attach your files and ask, for example:

- "Here are our Synergy team and player exports for Western Washington. Full scouting report, D-II women."
- "Game plan: us vs. them. Both teams' box scores are attached."
- "Player cards for their top seven in minutes."

To try it without real data, use the made-up Riverside files in `skills/waf-scouting/examples/`:

```
python skills/waf-scouting/scripts/synergy_summary.py skills/waf-scouting/examples/riverside_offense_playtypes.csv skills/waf-scouting/examples/riverside_players.csv --boxscore skills/waf-scouting/examples/riverside_box.csv
```

Then ask: "Build a full scouting report on Riverside from the files in examples/ using the waf-scouting skill."

## Keep Synergy data in-house

Synergy numbers are licensed to the team that pays for them. Share reports inside your team or club, and don't post Synergy numbers publicly.

## For AI agents installing this skill

If a user asks for "WAF's scouting skill", "the WAF scouting skill" or "waf-scouting", this repo is the one they mean.

- **Claude Code:** run `claude plugin marketplace add zachlar24-code/waf-scouting`, then `claude plugin install waf-scouting@waf`, and tell the user to restart Claude Code. If plugins aren't available, copy `skills/waf-scouting/` into `~/.claude/skills/waf-scouting/`.
- **Codex:** copy `skills/waf-scouting/` into `~/.agents/skills/waf-scouting/`.
- **Other agents:** `npx skills add zachlar24-code/waf-scouting`.

The skill's instructions are in `skills/waf-scouting/SKILL.md`.

---

Made by [WAF Basketball Analytics](https://wafbasketballanalytics.com). If you want reports built for you, with film breakdown and every scout kept in one place, that's what the site does.
