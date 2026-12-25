# Product plan

## Who uses it?

A first-time scorer watching TV, a family at a youth game, or a student entering a paper scorebook afterward. Let them start with team names and numbered placeholders. Allow a detailed roster for one or both sides. Keep unknown stats distinct from zero. A league should be optional.

## Proposed instructor demo

- **Home** lists recent and unfinished games by season. Start or resume a game.
- **Setup** selects teams, lineups and editable rules. Offer youth, professional-style and custom starting points. Check actual league rules before claiming compliance.
- **Scorecard** places hitters down the left and innings across the top. Draw paths around diamonds as runners advance. Highlight the batter. Explain shorthand in plain language. Allow repeated trips to the plate in one inning, substitutions, steals, corrections and undo.
- **Game review** shows the line score, box score and play history. Support paper entry and printing.
- **Player** shows game logs, trends and season or career totals. Start with hits, at-bats, walks, runs and batting average. Add OBP, SLG and OPS once their inputs are captured.
- **Team** shows record, runs for and against, roster leaders and schedule with a season selector.

Start with plate appearances and separate runner events. Guided buttons and later typed notation should create the same play. Suggest destinations and let the scorer confirm or change them. In the draft, singles send both runners home from scoring position. Real advancement depends on the play.

## Proposed implementation

Keep baseball rules in plain Python functions independent of Django. Render HTML with Django templates and local CSS. Use Django models and migrations with SQLite. Start with unittest for scoring and Django TestCase for persistence.

- Players retain their identity. Roster entries connect player, team, season and jersey number.
- Games reference two teams, a season and a snapshot of rules. Preserve lineup order and substitutions. Configurable rules can include innings, outs, run caps, continuous batting, ties and extra innings.
- Store ordered plays and runner movements together in a transaction. Save after each play. Rebuild the game from the corrected history. Test undo across inning boundaries and resume after closing.
- Compute season AVG from total hits divided by total at-bats. Display a dash at zero at-bats. A walk adds a plate appearance without adding an at-bat. Track pitching and fielding later.

A laptop can serve the entire app locally with no internet. A phone can connect over a local network if explicitly enabled. Independent offline phone scoring needs local browser storage and a plan for conflicting edits. Defer shared hosting, permissions, live spectators and PostgreSQL until collaboration warrants them. Keep student data local by default and use fictional players for demonstrations.
