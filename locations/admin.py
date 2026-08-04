from django.contrib import admin
from .models import State, Ward, LGA, PollingUnit

@admin.register(State)
class StateAdmin(admin.ModelAdmin):

    list_display = (
        "name",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )

@admin.register(LGA)
class LGAAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "state",
    )

    list_filter = (
        "state",
    )

    search_fields = (
        "name",
        "state__name",
    )

    ordering = (
        "state__name",
        "name",
    )

    autocomplete_fields = (
        "state",
    )

@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "lga",
        "state",
    )

    list_filter = (
        "lga",
        "lga__state",
    )

    search_fields = (
        "name",
        "lga__name",
        "lga__state__name",
    )

    autocomplete_fields = (
        "lga",
    )

    ordering = (
        "lga__state__name",
        "lga__name",
        "name",
    )

@admin.register(PollingUnit)
class PollingUnitAdmin(admin.ModelAdmin):

    list_display = (
        "code",
        "name",
        "ward",
        "lga",
        "state",
    )

    list_filter = (
        "ward",
        "ward__lga",
        "ward__lga__state",
    )

    search_fields = (
        "code",
        "name",
        "ward__name",
        "ward__lga__name",
    )

    autocomplete_fields = (
        "ward",
    )

    ordering = (
        "ward__lga__state__name",
        "ward__lga__name",
        "ward__name",
        "name",
    )

    list_per_page = 50        