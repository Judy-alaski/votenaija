from django.db import models
from django.contrib.auth.models import User

from locations.models import State, LGA


class UserProfile(models.Model):

    class Role(models.TextChoices):
        VOTER = "VOTER", "Voter"
        OBSERVER = "OBSERVER", "Observer"
        AGENT = "AGENT", "Party Agent"
        COLLATION = "COLLATION", "Collation Officer"
        ADMIN = "ADMIN", "Administrator"

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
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

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.VOTER,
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

    is_verified = models.BooleanField(
        default=False,
        db_index=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["user__username"]
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"

    def __str__(self):
        return self.user.get_username()

    @property
    def full_name(self):
        full_name = self.user.get_full_name().strip()
        return full_name if full_name else self.user.username