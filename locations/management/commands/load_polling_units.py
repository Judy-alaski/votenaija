import json

from django.core.management.base import BaseCommand
from locations.models import (State, LGA, Ward, PollingUnit)


class Command(BaseCommand):

    help = "Load wards and polling units"

    def handle(self, *args, **kwargs):

        file_path = "data/polling_units.json"

        with open(
            file_path,
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        ward_count = 0
        polling_unit_count = 0

        for state_data in data:

            state_name = (
                state_data["state"]
                .replace("-", " ")
                .title()
            )

            try:

                state = State.objects.get(
                    name__iexact=state_name
                )

            except State.DoesNotExist:

                self.stdout.write(
                    self.style.WARNING(
                        f"State not found: {state_name}"
                    )
                )

                continue

            for lga_data in state_data["lgas"]:

                lga_name = (
                    lga_data["lga"]
                    .replace("-", " ")
                    .title()
                )

                try:

                    lga = LGA.objects.get(
                        state=state,
                        name__iexact=lga_name
                    )

                except LGA.DoesNotExist:

                    self.stdout.write(
                        self.style.WARNING(
                            f"LGA not found: {lga_name}"
                        )
                    )

                    continue

                for ward_data in lga_data["wards"]:

                    ward_name = (
                        ward_data["ward"]
                        .replace("-", " ")
                        .title()
                    )

                    ward, created = Ward.objects.get_or_create(
                        name=ward_name,
                        lga=lga
                    )

                    if created:
                        ward_count += 1

                    for pu_name in ward_data["polling_units"]:

                        pu_name = (
                            pu_name
                            .replace("-", " ")
                            .title()
                        )

                        _, created = (
                            PollingUnit.objects.get_or_create(
                                ward=ward,
                                name=pu_name,
                                defaults={
                                    "code": ""
                                }
                            )
                        )

                        if created:
                            polling_unit_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"{ward_count} wards loaded"
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"{polling_unit_count} polling units loaded"
            )
        )