import csv
import os

from django.core.management.base import BaseCommand
from locations.models import State, LGA


class Command(BaseCommand):

    help = "Load Nigerian LGAs"

    def handle(self, *args, **kwargs):

        folder = "data/states"

        count = 0

        for filename in os.listdir(folder):

            if not filename.endswith(".csv"):
                continue

            filepath = os.path.join(folder, filename)

            with open(filepath, encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    state_name = row["state_name"].strip()
                    lga_name = row["name"].strip()

                    state, _ = State.objects.get_or_create(
                        name=state_name
                    )

                    _, created = LGA.objects.get_or_create(
                        state=state,
                        name=lga_name
                    )

                    if created:
                        count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"{count} LGAs loaded successfully"
            )
        )