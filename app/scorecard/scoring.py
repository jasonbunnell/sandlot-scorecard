LABELS = {
    "Ball": "Ball", "Strike": "Strike", "Foul": "Foul", "K": "Strikeout",
    "1B": "Single", "2B": "Double", "3B": "Triple", "HR": "Home run",
    "BB": "Walk", "OUT": "Batter out",
}
STEPS = {"1B": 1, "2B": 2, "3B": 3, "HR": 4, "BB": 1}


def advance(bases, batter, moves):
    play = batter["p"]
    step = STEPS[play]
    occupied = {runner["b"] for runner in bases}
    if play in ("1B", "2B", "3B") and occupied:
        if not isinstance(moves, dict) or set(moves) != {str(b) for b in occupied}:
            raise ValueError("Confirm runner destinations.")
    elif moves:
        raise ValueError("Unexpected runner moves.")

    ahead = 4
    for runner in sorted(bases, key=lambda r: -r["b"]):
        base = runner["b"]
        if play == "BB":
            dest = base + int(all(i in occupied for i in range(1, base)))
        elif play == "HR":
            dest = 4
        else:
            dest = moves[str(base)]
            if type(dest) is not int or (dest and not (step < dest <= ahead and dest >= base)):
                raise ValueError("Check runner destinations.")
        runner["b"] = dest
        if 0 < dest < 4:
            ahead = dest - 1
    batter["b"] = step
    bases.append(batter)


def replay(teams, events):
    half = balls = strikes = outs = 0
    done = False
    bases, scores, lines, cards = [], [0, 0], [[0], []], [[], []]
    last = ""
    for play, moves in events:
        if done or not isinstance(play, str) or play not in LABELS:
            raise ValueError("Invalid play.")
        inning, team = divmod(half, 2)
        hitter = len(cards[team]) % 9
        name = teams[team][hitter + 1]
        last = f"{name} · {LABELS[play]}"
        if play == "Ball":
            balls += 1
            if balls < 4:
                continue
            play = "BB"
        elif play == "Foul":
            strikes = min(2, strikes + 1)
            continue
        elif play == "Strike":
            strikes += 1
            if strikes < 3:
                continue
            play = "K"

        last = f"{name} · {LABELS[play]}"
        balls = strikes = 0
        entry = dict(i=hitter, n=inning, p=play, b=0)
        cards[team].append(entry)
        if play in ("OUT", "K"):
            outs += 1
        else:
            advance(bases, entry, moves)
            runs = sum(r["b"] == 4 for r in bases)
            scores[team] += runs
            lines[team][inning] += runs
            outs += sum(r["b"] == 0 for r in bases)
            bases = [r for r in bases if 0 < r["b"] < 4]
        if outs > 3:
            raise ValueError("Too many outs.")
        if inning >= 8:
            visitor, home = scores
            done = (home > visitor and (team == 1 or outs == 3)) or (
                team == 1 and outs == 3 and visitor > home
            )
        if outs == 3 and not done:
            half += 1
            bases = []
            outs = 0
            lines[half % 2].append(0)
    return dict(t=half % 2, n=half // 2, balls=balls, strikes=strikes, outs=outs,
                done=done, bases=bases, scores=scores, lines=lines, cards=cards, last=last)
