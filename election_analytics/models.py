from django.db import models
from locations.models import State
from elections.models import Election


class PVCStats(models.Model):

    state = models.ForeignKey(
        State,
        on_delete=models.CASCADE,
        related_name="pvc_statistics"
    )

    election = models.ForeignKey(
        Election,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    
    # ==============================
    # OFFICIAL INEC PVC STATISTICS
    # ==============================

    registered_voters = models.PositiveIntegerField(
        default=0,
        help_text="Total registered voters."
    )

    pvc_collected = models.PositiveIntegerField(
        default=0,
        help_text="Total Permanent Voter Cards collected."
    )

    # ==============================
    # ELECTION DAY STATISTICS
    # ==============================

    accredited_voters = models.PositiveIntegerField(
        default=0,
        help_text="Total accredited voters."
    )

    votes_cast = models.PositiveIntegerField(
        default=0,
        help_text="Total votes cast."
    )

    valid_votes = models.PositiveIntegerField(
        default=0,
        help_text="Total valid votes."
    )

    rejected_votes = models.PositiveIntegerField(
        default=0,
        help_text="Total rejected votes."
    )

    source = models.CharField(
        max_length=100,
        default="INEC"
    )

    class Meta:
        
        ordering = ["state__name"]
        verbose_name = "Election Statistics"
        verbose_name_plural = "Election Statistics"

    # =====================================
    # AUTOMATIC CALCULATED STATISTICS
    # =====================================

    @property
    def uncollected_pvcs(self):
        return self.registered_voters - self.pvc_collected

    @property
    def pvc_collection_percentage(self):

        if self.registered_voters == 0:
            return 0

        return round(
            (self.pvc_collected / self.registered_voters) * 100,
            2
        )

    @property
    def uncollected_percentage(self):

        if self.registered_voters == 0:
            return 0

        return round(
            (self.uncollected_pvcs / self.registered_voters) * 100,
            2
        )

    @property
    def turnout_percentage(self):

        if self.registered_voters == 0:
            return 0

        return round(
            (self.votes_cast / self.registered_voters) * 100,
            2
        )

    @property
    def accreditation_percentage(self):

        if self.registered_voters == 0:
            return 0

        return round(
            (self.accredited_voters / self.registered_voters) * 100,
            2
        )

    @property
    def valid_vote_percentage(self):

        if self.votes_cast == 0:
            return 0

        return round(
            (self.valid_votes / self.votes_cast) * 100,
            2
        )

    @property
    def rejected_vote_percentage(self):

        if self.votes_cast == 0:
            return 0

        return round(
            (self.rejected_votes / self.votes_cast) * 100,
            2
        )

    def __str__(self):

        return f"{self.state.name} ({self.election.election})"
    
    