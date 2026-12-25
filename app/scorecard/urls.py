from django.urls import path
from . import views

urlpatterns = [
    path("", views.history, name="history"),
    path("games/new/", views.new_game, name="new"),
    path("games/<int:pk>/", views.scorecard, name="game"),
    path("teams/", views.teams, name="teams"),
    path("teams/new/", views.edit_team, name="add"),
    path("teams/<int:pk>/", views.edit_team, name="edit"),
]
