from django.db import migrations, models
import scorecard.models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Game", fields=[
            ("id", models.IntegerField(primary_key=True, serialize=False)),
            ("teams", models.JSONField(default=scorecard.models.lineups)),
            ("events", models.JSONField(default=list)),
            ("revision", models.PositiveIntegerField(default=0)),
        ])
    ]
