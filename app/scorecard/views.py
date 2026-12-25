import json

from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django import forms
from django.db.models import Q
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .models import Game, Team, lineups
from .scoring import LABELS, replay


def valid_teams(teams):
    return isinstance(teams, list) and len(teams) == 2 and all(
        isinstance(team, list) and len(team) == 10 and all(
            isinstance(name, str) and name.strip() and len(name) <= 32 for name in team
        ) for team in teams
    )


def snapshot(game):
    return dict(teams=game.teams, count=len(game.events), revision=game.revision,
                state=replay(game.teams, game.events), labels=LABELS, saved=[game.visitor_id, game.home_id])


@never_cache
@require_http_methods(["GET", "POST"])
def scorecard(request, pk):
    game = get_object_or_404(Game, pk=pk)
    if request.method == "GET":
        return render(request, "game.html", {"game": snapshot(game)})

    try:
        data = json.loads(request.body)
        if not isinstance(data, dict) or type(data.get("revision")) is not int:
            raise ValueError
        action = data.get("action")
        if action == "play":
            game.events.append([data.get("play"), data.get("moves")])
        elif action == "undo" and game.events:
            game.events.pop()
        elif action == "edit" and valid_teams(data.get("teams")):
            for index, team_id in enumerate((game.visitor_id, game.home_id)):
                if team_id and game.teams[index] != data["teams"][index]:
                    raise ValueError
            game.teams = data["teams"]
        else:
            raise ValueError
        game.revision += 1
        result = snapshot(game)
    except ValueError:
        return JsonResponse({"error": "Invalid game entry."}, status=400)

    if data["revision"] != game.revision - 1 or not Game.objects.filter(
        pk=pk, revision=data["revision"]
    ).update(teams=game.teams, events=game.events, revision=game.revision):
        return JsonResponse({"error": "Game changed. Reload before scoring."}, status=409)
    return JsonResponse(result)


class TeamForm(forms.ModelForm):
    roster = forms.CharField(widget=forms.Textarea, label="Players (one per line)",
                             help_text="Use unique names. Nine players are required to start a game.")

    class Meta:
        model = Team
        fields = ["name", "info", "coaches", "roster"]

    def clean_roster(self):
        names = [n.strip() for n in self.cleaned_data["roster"].splitlines() if n.strip()]
        if any(len(n) > 32 for n in names) or len(set(names)) != len(names):
            raise forms.ValidationError("Use distinct player names of up to 32 characters.")
        return names


def edit_team(request, pk=None):
    team = get_object_or_404(Team, pk=pk) if pk else Team()
    form = TeamForm(request.POST if request.method == "POST" else None,
                    instance=team, initial={"roster": "\n".join(team.roster)})
    if form.is_valid():
        form.save()
        return redirect("teams")
    return render(request, "edit.html", {"form": form})


def batting(rows):
    ab = sum(r["p"] != "BB" for r in rows)
    hits = sum(r["p"] in ("1B", "2B", "3B", "HR") for r in rows)
    runs = sum(r["b"] == 4 for r in rows)
    return [ab, hits, runs, len(rows) - ab, f"{hits / ab:.3f}".lstrip("0") if ab else "—"]


def teams(request):
    clubs = list(Team.objects.all())
    for club in clubs:
        players = {name: [] for name in club.roster}
        total = []
        for game in Game.objects.filter(Q(visitor=club) | Q(home=club)):
            side = int(game.home_id == club.pk)
            rows = replay(game.teams, game.events)["cards"][side]
            total.extend(rows)
            for row in rows:
                name = game.teams[side][row["i"] + 1]
                players.setdefault(name, []).append(row)
        club.stats = batting(total)
        club.players = [(name, batting(rows)) for name, rows in players.items()]
    return render(request, "teams.html", {"clubs": clubs})


def history(request):
    games = list(Game.objects.order_by("-pk"))
    for game in games:
        game.state = replay(game.teams, game.events)
        game.inning = game.state["n"] + 1
    return render(request, "history.html", {"games": games})


def new_game(request):
    clubs = list(Team.objects.values("id", "name", "roster"))
    error = ""
    if request.method == "POST":
        sides = lineups()
        ids = []
        for i in range(2):
            key = request.POST.get(f"team{i}", "")
            if not key:
                ids.append(None)
                continue
            club = next((c for c in clubs if str(c["id"]) == key), None)
            names = request.POST.getlist(f"order{i}")
            if not club or len(names) != 9 or len(set(names)) != 9 or not set(names) <= set(club["roster"]):
                error = "Choose nine different roster players for each saved team."
                break
            sides[i] = [club["name"], *names]
            ids.append(club["id"])
        if not error and ids[0] and ids[0] == ids[1]:
            error = "Select two different teams."
        if not error:
            game = Game.objects.create(teams=sides, visitor_id=ids[0], home_id=ids[1])
            return redirect("game", pk=game.pk)
    return render(request, "new.html", {"clubs": clubs, "error": error})
