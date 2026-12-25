# Teaching plan

Give each student something they can change on day one. Let them pick names, colors, fonts, rules and features. Demonstrate a complete workflow, build one small change together and leave time for a personal experiment.

## Two editions

1. Instructor edition with fictional seasons, working scorecard, team and player pages. Keep checkpoints, demonstrations and solutions available for catch-up.
2. Student starter with editable settings, sample roster, basic scoring and local save/resume. Give the group a shared working copy and each student an independent copy. Teach backups before distributing updates. Preserve personal changes.

Keep runnable Python in each student's Linux Mint project folder. Give each student Markdown lessons in their own Obsidian folder with Start Here, My Ideas, Journal, Linux, Python, Scorekeeping, SQL, Web and Challenges. Avoid required plugins. Keep instructor notes and solutions separate.

## Suggested progression

| Project | Skills |
|---|---|
| Find and run the starter, change a color | Linux paths, terminal, editor, CSS, backups |
| Rename the team and print a lineup | Strings, variables, lists and loops |
| Calculate batting average | Division, functions, conditions and tests |
| Score a paper inning together | Position numbers, notation and runner paths |
| Model a batting order and undo a play | Dictionaries, state and history |
| Save a roster and query a season | Files, SQLite, joins and totals |
| Add a player page | Django views, URLs, templates and forms |
| Choose and demonstrate a feature | Planning, testing, Git and collaboration |

Introduce Thonny and local Git gradually. Match each project to Minecraft concepts once the book edition is confirmed. Offer extensions ranging from dark mode and CSV imports to pitch counts, charts, team permissions and live sharing.

## Example exercise — Batting average

Predict the result for 3 hits in 10 at-bats. Write a function, try 0 hits in 4 at-bats, then try 0 in 0. Explain the difference in your journal. Challenge yourself to display three decimal places and a dash when there are no at-bats.

Instructor hints progress from asking what division means, to checking the denominator, to returning early. A possible solution follows.

```python
def batting_average(hits, at_bats):
    if at_bats == 0:
        return None
    return hits / at_bats

assert batting_average(3, 10) == 0.3
assert batting_average(0, 4) == 0
assert batting_average(0, 0) is None
```

For each lesson include prerequisites, timing, a demo, guided practice, hints, a challenge, reflection, common mistakes and a tested instructor solution.

## Open questions for later

- Meeting frequency, session length, homework and take-home computers
- Instructor Python experience and preferred balance of demonstration and group work
- Minecraft book edition and chapter alignment
- Timing of Git, AI assistance and independent phone support
- Final course and app names
