from django.utils import timezone
from django.db import models


def lineups():
    return [[name] + [f"Player {i}" for i in range(1, 10)] for name in ("Visitor", "Home")]


class Team(models.Model):
    name = models.CharField(max_length=32, unique=True)
    info = models.CharField(max_length=200, blank=True)
    coaches = models.CharField(max_length=200, blank=True)
    roster = models.JSONField(default=list)

    class Meta:
        ordering = ["name"]


class Game(models.Model):
    id = models.AutoField(primary_key=True)
    visitor = models.ForeignKey(Team, null=True, related_name="away_games", on_delete=models.PROTECT)
    home = models.ForeignKey(Team, null=True, related_name="home_games", on_delete=models.PROTECT)
    created = models.DateTimeField(default=timezone.now, null=True)
    teams = models.JSONField(default=lineups)
    events = models.JSONField(default=list)
    revision = models.PositiveIntegerField(default=0)
