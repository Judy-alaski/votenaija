from django.db import models
from django.contrib.auth.models import User
from locations.models import State, LGA, Ward, PollingUnit


class UserProfile(models.Model):

    class Role(models.TextChoices):
        CITIZEN = "CITIZEN", "Citizen"
        OBSERVER = "OBSERVER", "Observer"
        PARTY_AGENT = "PARTY_AGENT", "Party Agent"
        INEC_OFFICIAL = "INEC_OFFICIAL", "INEC Official"
        ADMIN = "ADMIN", "Administrator"

    class VerificationStatus(models.TextChoices):
        PENDING = "PENDING", "Pending"
        VERIFIED = "VERIFIED", "Verified"
        REJECTED = "REJECTED", "Rejected"

    verification_status = models.CharField(
        max_length=20,
        choices=VerificationStatus.choices,
        default=VerificationStatus.PENDING,
        db_index=True,
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True,
    )

    state = models.ForeignKey(
        State,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_profiles",
    )

    lga = models.ForeignKey(
        LGA,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_profiles",
    )

    ward = models.ForeignKey(
        Ward,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_profiles",
    )

    polling_unit = models.ForeignKey(
        PollingUnit,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_profiles",
    )

    pvc_number = models.CharField(
        max_length=30,
        blank=True,
        help_text="Optional PVC number.",
    )

    bio = models.TextField(
        blank=True,
        help_text="Short biography or description.",
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CITIZEN,
        db_index=True,
    )

    has_pvc = models.BooleanField(
        default=False,
        verbose_name="Has PVC",
    )

    will_vote = models.BooleanField(
        default=False,
        verbose_name="Will Vote",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["state", "user__username"]
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"

    def __str__(self):
        return self.user.get_username()

    @property
    def full_name(self):

        return (
            self.user.get_full_name()
            or self.user.username
        )