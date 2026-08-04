from django.contrib import admin
from .models import PVCStats


@admin.register(PVCStats)
class PVCStatsAdmin(admin.ModelAdmin):

    list_display = (
        "state",
        "election",
        "registered_voters",
        "pvc_collected",
        "accredited_voters",
        "votes_cast",
        "turnout_percentage",
    )

    list_filter = (
        "state",
        "election",
    )

    search_fields = (
        "state__name",
        "election__election",
    )

    autocomplete_fields = (
        "state",
        "election",
    )

    readonly_fields = (
        "uncollected_pvcs",
        "pvc_collection_percentage",
        "uncollected_percentage",
        "turnout_percentage",
        "accreditation_percentage",
        "valid_vote_percentage",
        "rejected_vote_percentage",
    )

    fieldsets = (
        (
            "Election",
            {
                "fields": (
                    "election",
                    "state",
                    "source",
                )
            },
        ),
        (
            "PVC Statistics",
            {
                "fields": (
                    "registered_voters",
                    "pvc_collected",
                    "uncollected_pvcs",
                    "pvc_collection_percentage",
                    "uncollected_percentage",
                )
            },
        ),
        (
            "Election Day Statistics",
            {
                "fields": (
                    "accredited_voters",
                    "votes_cast",
                    "valid_votes",
                    "rejected_votes",
                    "turnout_percentage",
                    "accreditation_percentage",
                    "valid_vote_percentage",
                    "rejected_vote_percentage",
                )
            },
        ),
    )

    ordering = (
        "state__name",
    )

    list_per_page = 36