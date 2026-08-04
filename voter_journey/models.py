from django.db import models
from django.contrib.auth.models import User

from locations.models import (
    State,
    LGA,
    Ward,
    PollingUnit,
)


class VoterJourney(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="voter_journeys"
    )

    election_year = models.PositiveIntegerField(
        default=2027
    )

    # ===========================
    # USER LOCATION
    # ===========================

    state = models.ForeignKey(
        State,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    lga = models.ForeignKey(
        LGA,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    ward = models.ForeignKey(
        Ward,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    polling_unit = models.ForeignKey(
        PollingUnit,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # ===========================
    # VOTER JOURNEY
    # ===========================

    registered_for_pvc = models.BooleanField(
        default=False
    )

    pvc_collected = models.BooleanField(
        default=False
    )

    polling_unit_confirmed = models.BooleanField(
        default=False
    )

    intends_to_vote = models.BooleanField(
        default=False
    )

    voted = models.BooleanField(
        default=False
    )

    # ===========================
    # ADMIN VERIFICATION
    # ===========================

    registration_verified = models.BooleanField(
        default=False
    )

    pvc_verified = models.BooleanField(
        default=False
    )

    # ===========================
    # TIMESTAMPS
    # ===========================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = [
            "-election_year",
            "user"
        ]

        unique_together = (
            "user",
            "election_year"
        )

        verbose_name = "Voter Journey"
        verbose_name_plural = "Voter Journeys"

    # ===========================
    # CALCULATED PROPERTIES
    # ===========================

    @property
    def progress(self):

        completed = 0

        if self.registered_for_pvc:
            completed += 1

        if self.pvc_collected:
            completed += 1

        if self.polling_unit_confirmed:
            completed += 1

        if self.intends_to_vote:
            completed += 1

        if self.voted:
            completed += 1

        return round((completed / 5) * 100)

    @property
    def next_step(self):

        if not self.registered_for_pvc:
            return "Register for PVC"

        if not self.registration_verified:
            return "Awaiting Registration Verification"

        if not self.pvc_collected:
            return "Collect Your PVC"

        if not self.pvc_verified:
            return "Awaiting PVC Verification"

        if not self.polling_unit_confirmed:
            return "Confirm Polling Unit"

        if not self.intends_to_vote:
            return "Declare Intention to Vote"

        if not self.voted:
            return "Vote on Election Day"

        return "Journey Completed"

    def __str__(self):

        return f"{self.user.username} - {self.election_year}"
    

class VerificationDocument(models.Model):

    REGISTRATION = "registration"
    PVC = "pvc"

    DOCUMENT_TYPES = [
        (REGISTRATION, "PVC Registration Slip"),
        (PVC, "PVC Collection Proof"),
    ]

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

    STATUS_CHOICES = [
        (PENDING, "Pending"),
        (APPROVED, "Approved"),
        (REJECTED, "Rejected"),
    ]

    voter_journey = models.ForeignKey(
        VoterJourney,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    document_type = models.CharField(
        max_length=20,
        choices=DOCUMENT_TYPES
    )

    document = models.FileField(
        upload_to="verification_documents/"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=PENDING
    )

    admin_comment = models.TextField(
        blank=True
    )

    verified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="verified_documents"
    )

    verified_at = models.DateTimeField(
        null=True,
        blank=True
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ["-uploaded_at"]

        verbose_name = "Verification Document"

        verbose_name_plural = "Verification Documents"

    def __str__(self):

        return (
            f"{self.voter_journey.user.username} - "
            f"{self.get_document_type_display()}"
        )    