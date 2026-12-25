import json

from django.test import TestCase


from .models import Game, Team


class GameTests(TestCase):
    def setUp(self):
        self.game = Game.objects.create()
        self.url = f"/games/{self.game.pk}/"

    def post(self, revision, action, **fields):
        return self.client.post(self.url, json.dumps(dict(revision=revision, action=action, **fields)),
                                content_type="application/json")

    def test_resume_and_undo(self):
        self.assertContains(self.client.get(self.url), "Sandlot Scorecard")
        self.assertEqual(self.post(0, "play", play="HR").status_code, 200)
        self.assertEqual(self.post(0, "play", play="Ball").status_code, 409)
        saved = self.client.get(self.url).context["game"]
        self.assertEqual(saved["state"]["scores"], [1, 0])
        self.assertEqual(self.post(1, "undo").json()["count"], 0)

    def test_edit_and_replace(self):
        teams = self.post(0, "play", play="Ball").json()["teams"]
        teams[0][0] = "Owls"
        self.assertEqual(self.post(1, "edit", teams=teams).json()["count"], 1)
        self.assertRedirects(self.client.post("/games/new/"), "/games/2/")
        self.assertEqual(Game.objects.get(pk=2).events, [])
        self.assertEqual(len(Game.objects.get(pk=1).events), 1)
        self.assertContains(self.client.get("/"), "Owls")
        self.assertEqual(self.client.get(self.url).context["game"]["teams"], teams)

    def test_invalid_play(self):
        self.assertEqual(self.post(0, "play", play="BAD").status_code, 400)
        self.assertEqual(self.client.get(self.url).context["game"]["count"], 0)

    def test_saved_lineups(self):
        roster = [f"Hitter {i}" for i in range(12)]
        self.assertRedirects(self.client.post("/teams/new/", {
            "name": "Bears", "coaches": "Lee", "roster": "\n".join(roster)
        }), "/teams/")
        team = Team.objects.get()
        for order in [[], roster[:8], roster[:10], roster[:8] + ["fake"], [roster[0]] * 9]:
            response = self.client.post("/games/new/", {"team0": team.pk, "order0": order})
            self.assertContains(response, "Choose nine")
        self.assertEqual(Game.objects.count(), 1)
        order = roster[2:11][::-1]
        response = self.client.post("/games/new/", {"team0": team.pk, "order0": order})
        self.url = response.url
        self.assertEqual(self.post(0, "play", play="HR").json()["teams"][0], ["Bears", *order])
        team.roster = roster[:9]
        team.save()
        club = self.client.get("/teams/").context["clubs"][0]
        self.assertEqual(club.stats, [1, 1, 1, 0, "1.000"])
        self.assertIn((order[0], club.stats), club.players)
        self.assertEqual(self.post(1, "edit", teams=self.game.teams).status_code, 400)
        self.assertEqual(self.client.get(self.url).context["game"]["teams"][0][1], order[0])
