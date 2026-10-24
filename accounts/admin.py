from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "state",
        "role",
        "verification_status",
        "has_pvc",
        "will_vote",
    )

    list_filter = (
        "role",
        "verification_status",
        "state",
        "has_pvc",
        "will_vote",
    )

    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "pvc_number",
    )

    autocomplete_fields = (
        "user",
        "state",
        "lga",
        "ward",
        "polling_unit",
    )