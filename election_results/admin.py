from django.contrib import admin

from .models import (
    ResultSheet,
    CandidateVote,
    ResultSubmission,
    SupportingEvidence,
    Verification,
)

class CandidateVoteInline(admin.TabularInline):
    model = CandidateVote

    extra = 0

    autocomplete_fields = (
        "candidate",
    )

    show_change_link = True

@admin.register(ResultSheet)
class ResultSheetAdmin(admin.ModelAdmin):

    list_display = (
        "result_sheet_number",
        "election",
        "polling_unit",
        "accredited_voters",
        "valid_votes",
        "rejected_votes",
        "total_votes_cast",
        "declared_at",
    )

    list_filter = (
        "election",
        "declared_at",
    )

    search_fields = (
        "result_sheet_number",
        "polling_unit__name",
    )

    autocomplete_fields = (
        "election",
        "polling_unit",
    )

    readonly_fields = (
        "public_id",
        "total_votes_cast",
        "created_at",
        "updated_at",
    )

    inlines = [
        CandidateVoteInline,
    ]

    ordering = (
        "-declared_at",
    )

    list_per_page = 25

class SupportingEvidenceInline(admin.TabularInline):

    model = SupportingEvidence

    extra = 0

class VerificationInline(admin.TabularInline):

    model = Verification

    extra = 0

    autocomplete_fields = (
        "reviewer",
    )

@admin.register(ResultSubmission)
class ResultSubmissionAdmin(admin.ModelAdmin):

    list_display = (
        "public_id",
        "election",
        "polling_unit",
        "user",
        "submission_type",
        "current_status",
        "submitted_at",
    )

    list_filter = (
        "submission_type",
        "election",
    )

    search_fields = (
        "polling_unit__name",
        "user__username",
    )

    autocomplete_fields = (
        "election",
        "polling_unit",
        "user",
    )

    readonly_fields = (
        "public_id",
        "submitted_at",
        "updated_at",
    )

    inlines = [
        SupportingEvidenceInline,
        VerificationInline,
    ]

    ordering = (
        "-submitted_at",
    )

@admin.register(SupportingEvidence)
class SupportingEvidenceAdmin(admin.ModelAdmin):

    list_display = (
        "public_id",
        "result_submission",
        "evidence_type",
        "created_at",
    )

    list_filter = (
        "evidence_type",
    )

    autocomplete_fields = (
        "result_submission",
    )

    readonly_fields = (
        "public_id",
        "created_at",
        "updated_at",
    )

@admin.register(Verification)
class VerificationAdmin(admin.ModelAdmin):

    list_display = (
        "result_submission",
        "reviewer",
        "status",
        "reviewed_at",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "reviewer__username",
    )

    autocomplete_fields = (
        "result_submission",
        "reviewer",
    )

    readonly_fields = (
        "reviewed_at",
        "updated_at",
    )

                            
