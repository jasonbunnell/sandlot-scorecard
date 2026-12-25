# Sandlot Scorecard

Sandlot Scorecard is a web application built with Python, Django, and SQLite.  The goal is to build an app to keep score of a baseball game while learning to code with Python.

## App Layout

### Menu
- **Team** - a list of teams, their team info, players, coaches, etc.  Includes player and team stats.
- **Scorecards** - historical scorecards with game stats.
- **+ New Scorecard** - a button to create a new scorecard.

### Scorecard
The scorecard can use saved teams or "Visitor" and "Home".  If a saved team is used, a team lineup must be selected.  The user can re-order batting order using a drag and drop selector.  Each inning is a column.  The user should be able to toggle between Visitor and Home so scores for each team are recorded.

### Scoreboard
The scoreboard portion of the Scorecard shows current inning balls, strikes, and outs as well as runs scored.

## Run the Django version

From the project root, with Python 3.12–3.14 and uv installed, run

```sh
cd app
uv venv --allow-existing
uv pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py test scorecard
.venv/bin/python manage.py runserver
```

Open http://127.0.0.1:8000/ and leave the terminal running. For later sessions, run only the last command from `app/`. Once dependencies are installed, scoring works without internet access.

This is a local, single-scorekeeper app. Keep it on localhost. All browsers connected to the server share the scorecards in `app/db.sqlite3`. Stop the server before copying that file for a backup.

## Using the app

1. Open **Team** to add a team, coaches and players. Use a distinct name for each player. Batting totals include games in progress and follow the exact player name within that team.
2. Choose **+ New Scorecard**. Pick nine hitters for each saved team and drag them into batting order or use the arrows. Numbered Visitor and Home lineups are available without saved teams.
3. Record pitches or completed plays. Use the Visitor and Home buttons to review either side. Scoring follows the batting team and switches automatically after three outs. Undo can reverse the third out.
4. Open **Scorecards** to resume or review any game. Each game keeps its original lineup. Select **Game stats** or **Player** for game totals.

Python replays the saved events to calculate scores. A revision number guards against stale saves from another tab. The original Django game remains in history without links to saved teams.

## Original browser preview

The preview saves one game as JSON under `sandlot.game.1` in browser local storage. Use the same browser profile and file location to resume. Clearing site data can erase it. Django starts separately and does not import the preview save.


We're planning a Python course and a baseball scorebook for beginners aged 12–18 on Linux Mint. The first two students have no programming experience. They'll build features alongside *Learn to Program with Minecraft* by Craig Richardson. **Sandlot Scorecard** is a working name.

Open [Sandlot Scorecard](preview/index.html) in a browser. On Linux Mint, double-click the file or run `xdg-open preview/index.html`. It works offline.

1. Use **Edit teams** to name both teams and their nine hitters, or start with numbered players.
2. Record pitches or enter a completed result directly. Confirm runner destinations on singles, doubles and triples with runners aboard. Three outs switch sides automatically.
3. Use **Undo last entry** to correct pitches or plays, including the third out. Team and Player show current game totals.
4. Reopen the same file in the same browser to resume if local storage is available. **New game** replaces the current game after confirmation.

The browser version supports nine innings and extras. It assumes runners hold on batter outs and has no separate steals, errors or substitutions. When marking runner outs on hits, only send runners home if their runs count. Season history and course materials are still planned.

## Decisions and proposals

- **Agreed direction** — A mostly complete instructor demo, a small working starter for group projects, and independent student copies they can customize. Traditional paper-style scoring, offline use, multiple games per season and player and team dashboards are central goals.
- **Implementation** — Python 3, Django, Django templates, plain CSS, JavaScript and SQLite. Start with plate appearances. Add pitch tracking, accounts and sharing as optional projects.
- [Product and technical plan](docs/product.md) covers scope, data and offline use.
- [Teaching plan](docs/teaching.md) covers the student workflow, lesson format and open questions.

## Pick up here next time

Score a game alongside a paper scorecard. Compare inning totals and runner destinations, and record plays that need additional controls.
