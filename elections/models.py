from django.db import models
from locations.models import State


class ElectionCycle(models.Model):
    """
    Represents a complete election cycle,
    e.g. 2027 General Election.
    """

    UPCOMING = "Upcoming"
    ONGOING = "Ongoing"
    COMPLETED = "Completed"

    STATUS_CHOICES = [
        (UPCOMING, "Upcoming"),
        (ONGOING, "Ongoing"),
        (COMPLETED, "Completed"),
    ]

    name = models.CharField(
        max_length=200,
        unique=True
    )

    year = models.PositiveIntegerField()

    country = models.CharField(
        max_length=100,
        default="Nigeria"
    )

    description = models.TextField(
        blank=True
    )

    registration_start = models.DateField(
        null=True,
        blank=True
    )

    registration_end = models.DateField(
        null=True,
        blank=True
    )

    voting_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=UPCOMING
    )

    results_declared = models.BooleanField(
        default=False
    )

    is_active = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["-year"]

        verbose_name = "Election Cycle"

        verbose_name_plural = "Election Cycles"

    def __str__(self):

        return self.name


# ----------------------------------------------------


class ElectionPosition(models.Model):
    """
    Office being contested.
    """

    NATIONAL = "National"
    STATE = "State"
    LOCAL = "Local"

    LEVEL_CHOICES = [
        (NATIONAL, "National"),
        (STATE, "State"),
        (LOCAL, "Local"),
    ]

    name = models.CharField(
        max_length=100,
        unique=True
    )

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES
    )

    description = models.TextField(
        blank=True
    )

    display_order = models.PositiveIntegerField(
        default=1
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "display_order",
            "name"
        ]

        verbose_name = "Election Position"

        verbose_name_plural = "Election Positions"

    def __str__(self):

        return self.name


# ----------------------------------------------------


class Election(models.Model):
    """
    Individual election contest.
    """

    cycle = models.ForeignKey(
        ElectionCycle,
        on_delete=models.CASCADE,
        related_name="elections"
    )

    position = models.ForeignKey(
        ElectionPosition,
        on_delete=models.CASCADE,
        related_name="elections"
    )

    state = models.ForeignKey(
        State,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="elections"
    )

    name = models.CharField(
        max_length=200
    )

    election_date = models.DateField()

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = [
            "position__display_order",
            "name"
        ]

        unique_together = (
            "cycle",
            "position",
            "state",
        )

        verbose_name = "Election"

        verbose_name_plural = "Elections"

    def __str__(self):

        if self.state:
            return f"{self.state.name} {self.position.name} Election ({self.cycle.year})"

        return f"{self.position.name} Election ({self.cycle.year})"


# ----------------------------------------------------


class PoliticalParty(models.Model):
    """
    Registered political party.
    """

    name = models.CharField(
        max_length=150,
        unique=True
    )

    abbreviation = models.CharField(
        max_length=20,
        unique=True
    )

    logo = models.ImageField(
        upload_to="party_logos/",
        blank=True,
        null=True
    )

    slogan = models.CharField(
        max_length=250,
        blank=True
    )

    website = models.URLField(
        blank=True
    )

    date_founded = models.DateField(
        null=True,
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = [
            "name"
        ]

        verbose_name = "Political Party"

        verbose_name_plural = "Political Parties"

    def __str__(self):

        return f"{self.abbreviation} ({self.name})"
    
class Person(models.Model):

    GENDER_CHOICES = [
        ("M", "Male"),
        ("F", "Female"),
    ]

    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)

    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    nationality = models.CharField(
        max_length=100,
        default="Nigerian"
    )

    profile_photo = models.ImageField(
        upload_to="persons/",
        null=True,
        blank=True
    )

    biography = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    @property
    def full_name(self):
        names = [
            self.first_name,
            self.middle_name,
            self.last_name,
        ]
        return " ".join(filter(None, names))
    
    def __str__(self):
        return self.full_name

class Candidate(models.Model):

    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("WITHDRAWN", "Withdrawn"),
        ("DISQUALIFIED", "Disqualified"),
        ("DECEASED", "Deceased"),
    ]

    person = models.ForeignKey(
        "Person",
        on_delete=models.CASCADE,
        related_name="candidacies",
    )

    election = models.ForeignKey(
        "Election",
        on_delete=models.CASCADE,
        related_name="candidates",
    )

    political_party = models.ForeignKey(
        "PoliticalParty",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="candidates",
        help_text="Leave blank for independent candidates."
    )

    campaign_slogan = models.CharField(
        max_length=255,
        blank=True
    )

    manifesto_summary = models.TextField(
        blank=True
    )

    manifesto_document = models.FileField(
        upload_to="manifestos/",
        blank=True,
        null=True
    )

    campaign_website = models.URLField(
        blank=True
    )

    nomination_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ACTIVE"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = [
            "election",
            "person__last_name",
            "person__first_name",
        ]

        constraints = [

            models.UniqueConstraint(
                fields=["person", "election"],
                name="unique_person_per_election",
            ),
        ]

    def __str__(self):
        return f"{self.person.full_name} ({self.election.name})"

       