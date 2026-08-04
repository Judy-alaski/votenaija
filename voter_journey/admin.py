from django.contrib import admin
from .models import VoterJourney


@admin.register(VoterJourney)
class VoterJourneyAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "election_year",
        "state",
        "registered_for_pvc",
        "registration_verified",
        "pvc_collected",
        "pvc_verified",
        "polling_unit_confirmed",
        "intends_to_vote",
        "voted",
        "progress",
    )

    list_filter = (
        "election_year",
        "registered_for_pvc",
        "registration_verified",
        "pvc_collected",
        "pvc_verified",
        "intends_to_vote",
        "voted",
    )

    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "state__name",
    )

    readonly_fields = (
        "progress",
        "next_step",
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("User", {
            "fields": (
                "user",
                "election_year",
            )
        }),

        ("Location", {
            "fields": (
                "state",
                "lga",
                "ward",
                "polling_unit",
            )
        }),

        ("Voting Journey", {
            "fields": (
                "registered_for_pvc",
                "pvc_collected",
                "polling_unit_confirmed",
                "intends_to_vote",
                "voted",
            )
        }),

        ("Verification", {
            "fields": (
                "registration_verified",
                "pvc_verified",
            )
        }),

        ("Progress", {
            "fields": (
                "progress",
                "next_step",
            )
        }),

        ("Dates", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )
