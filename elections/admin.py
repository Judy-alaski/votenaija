from django.contrib import admin
from .models import (
    ElectionCycle,
    ElectionPosition,
    Election,
    PoliticalParty,
    Person,
    Candidate,
)

@admin.register(ElectionCycle)
class ElectionCycleAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "year",
        "country",
        "voting_date",
        "status",
        "results_declared",
        "is_active",
    )

    list_filter = (
        "status",
        "is_active",
        "results_declared",
        "year",
    )

    search_fields = (
        "name",
        "country",
    )

    ordering = (
        "-year",
    )

    list_per_page = 25

@admin.register(ElectionPosition)
class ElectionPositionAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "level",
        "display_order",
        "is_active",
    )

    list_filter = (
        "level",
        "is_active",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "display_order",
        "name",
    )

@admin.register(PoliticalParty)
class PoliticalPartyAdmin(admin.ModelAdmin):

    list_display = (
        "abbreviation",
        "name",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "abbreviation",
    )

    ordering = (
        "name",
    )

    list_per_page = 30

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "gender",
        "nationality",
    )

    list_filter = (
        "gender",
        "nationality",
    )

    search_fields = (
        "first_name",
        "middle_name",
        "last_name",
    )

    ordering = (
        "last_name",
        "first_name",
    )

    list_per_page = 50

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):

    list_display = (
        "person",
        "election",
        "political_party",
        "status",
    )

    list_filter = (
        "status",
        "political_party",
        "election",
    )

    search_fields = (
        "person__first_name",
        "person__last_name",
        "political_party__name",
    )

    autocomplete_fields = (
        "person",
        "election",
        "political_party",
    )

    ordering = (
        "person__last_name",
    )

    list_per_page = 50

class CandidateInline(admin.TabularInline):
    model = Candidate
    extra = 0

    autocomplete_fields = (
        "person",
        "political_party",
    )

@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "cycle",
        "position",
        "state",
        "election_date",
        "is_active",
    )

    list_filter = (
        "cycle",
        "position",
        "state",
        "is_active",
    )

    search_fields = (
        "name",
        "state__name",
        "position__name",
    )

    autocomplete_fields = (
        "cycle",
        "position",
        "state",
    )

    inlines = [
        CandidateInline,
    ]

    ordering = (
        "-election_date",
    )

    ordering = (
        "-election_date",
    )

    list_per_page = 25                    