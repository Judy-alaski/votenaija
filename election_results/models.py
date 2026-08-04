from django.db import models
import uuid
from elections.models import Election, Candidate
from django.core.exceptions import ValidationError
from locations.models import PollingUnit
from django.conf import settings


class ResultSheet(models.Model):
    """
    Represents the official polling unit result for a specific election.
    This corresponds to the official INEC EC8A (or equivalent) result.
    """

    election = models.ForeignKey(
        Election,
        on_delete=models.CASCADE,
        related_name="result_sheets",
    )

    polling_unit = models.ForeignKey(
        PollingUnit,
        on_delete=models.CASCADE,
        related_name="result_sheets",
    )

    public_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )

    result_sheet_number = models.CharField(
        max_length=100,
        unique=True,
        help_text="Official result sheet serial/reference number.",
    )

    accredited_voters = models.PositiveIntegerField(
        default=0,
        help_text="Number of accredited voters.",
    )

    valid_votes = models.PositiveIntegerField(
        default=0,
        help_text="Total valid votes.",
    )

    rejected_votes = models.PositiveIntegerField(
        default=0,
        help_text="Total rejected/invalid votes.",
    )

    declared_by = models.CharField(
        max_length=255,
        blank=True,
        help_text="Name of the election official who declared the result.",
    )

    declared_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Date and time the result was officially declared.",
    )

    uploaded_result_sheet = models.FileField(
        upload_to="election_results/result_sheets/",
        null=True,
        blank=True,
        help_text="Scanned copy (PDF/Image) of the official result sheet.",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.valid_votes < 0:
            raise ValidationError(
                {"valid_votes": "Valid votes cannot be negative."}
            )

        if self.rejected_votes < 0:
            raise ValidationError(
                {"rejected_votes": "Rejected votes cannot be negative."}
            )

        if self.accredited_voters < self.total_votes_cast:
            raise ValidationError(
                "Total votes cast cannot exceed accredited voters."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    @property
    def total_votes_cast(self):
        return self.valid_votes + self.rejected_votes

    def __str__(self):
        return f"{self.election.name} - {self.polling_unit.name}"

    class Meta:
        db_table = "result_sheets"

        verbose_name = "Result Sheet"
        verbose_name_plural = "Result Sheets"

        ordering = [
            "election",
            "polling_unit",
        ]

        indexes = [
            models.Index(
                fields=["election", "polling_unit"],
                name="rs_elec_poll_idx",
            ),
            models.Index(
                fields=["declared_at"],
                name="rs_declared_idx",
            ),
        ]

        constraints = [
            models.UniqueConstraint(
                fields=["election", "polling_unit"],
                name="unique_result_sheet_per_polling_unit",
            ),
        ]

class CandidateVote(models.Model):
    """
    Represents the votes received by a candidate
    on a single official ResultSheet.
    """

    result_sheet = models.ForeignKey(
        "ResultSheet",
        on_delete=models.CASCADE,
        related_name="candidate_votes",
    )

    candidate = models.ForeignKey(
        Candidate,
        on_delete=models.CASCADE,
        related_name="candidate_votes",
    )

    votes = models.PositiveIntegerField(
        default=0,
        help_text="Number of valid votes received by the candidate.",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )
    
    def clean(self):
        if (
        self.result_sheet
        and self.candidate
        and self.candidate.election_id != self.result_sheet.election_id
    ):
            raise ValidationError(
            "Candidate must belong to the same election as the Result Sheet."
        )
        
        if self.votes < 0:
            raise ValidationError(
            {"votes": "Votes cannot be negative."}
        )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)    

    class Meta:

        db_table = "candidate_votes"

        ordering = [
            "candidate",
        ]

        verbose_name = "Candidate Vote"

        verbose_name_plural = "Candidate Votes"

        indexes = [
            models.Index(
            fields=["candidate"],
            name="cv_cand_idx",
            ),
        ]

        constraints = [

            models.UniqueConstraint(
                fields=[
                    "result_sheet",
                    "candidate",
                ],
                name="unique_candidate_vote_per_result_sheet",
            )

        ]

    def __str__(self):
        return (
            f"{self.candidate.person.full_name} "
            f"({self.votes} votes)"
        )


class SubmissionType(models.TextChoices):
    OFFICIAL = "OFFICIAL", "Official"
    OBSERVER = "OBSERVER", "Observer"
    PARTY_AGENT = "PARTY_AGENT", "Party Agent"
    CITIZEN = "CITIZEN", "Citizen"
    MEDIA = "MEDIA", "Media"


class SubmissionStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    UNDER_REVIEW = "UNDER_REVIEW", "Under Review"
    VERIFIED = "VERIFIED", "Verified"
    REJECTED = "REJECTED", "Rejected"


class ResultSubmission(models.Model):
    """
    Represents a user's submission regarding the result
    of a polling unit during an election.
    """

    election = models.ForeignKey(
        Election,
        on_delete=models.CASCADE,
        related_name="result_submissions",
    )

    polling_unit = models.ForeignKey(
        PollingUnit,
        on_delete=models.CASCADE,
        related_name="result_submissions",
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="result_submissions",
    )

    public_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )

    submission_type = models.CharField(
        max_length=20,
        choices=SubmissionType.choices,
    )

    notes = models.TextField(
        blank=True,
        help_text="Additional comments provided by the submitter.",
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )
    
    def clean(self):
        if not self.user.is_active:
            raise ValidationError(
            "Inactive users cannot submit results."
        )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)       

    class Meta:
        db_table = "result_submissions"

        verbose_name = "Result Submission"
        verbose_name_plural = "Result Submissions"

        indexes = [
            models.Index(
                fields=["election"],
                name="submission_election_idx",
            ),
            
            models.Index(
                fields=["polling_unit"],
                name="sub_poll_idx",
            ),

            models.Index(
                fields=["user"],
                name="sub_user_idx",
            ),

            models.Index(
                fields=["submission_type"],
                name="sub_type_idx",
            ),
        ]

        ordering = [
            "-submitted_at",
        ]

    def __str__(self):
        return (
            f"{self.get_submission_type_display()} "
            f"submission by {self.user} "
            f"for {self.polling_unit.name}"
        )

    @property
    def current_status(self):
        latest = self.verifications.order_by("-reviewed_at").first()

        if latest:
            return latest.status

        return SubmissionStatus.PENDING
    
class EvidenceType(models.TextChoices):
    PHOTO = "PHOTO", "Photo"
    VIDEO = "VIDEO", "Video"
    DOCUMENT = "DOCUMENT", "Document"
    AUDIO = "AUDIO", "Audio"
    OTHER = "OTHER", "Other"


class SupportingEvidence(models.Model):
    """
    Represents evidence uploaded in support of a
    ResultSubmission.
    """

    result_submission = models.ForeignKey(
        ResultSubmission,
        on_delete=models.CASCADE,
        related_name="supporting_evidence",
    )

    public_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )

    evidence_type = models.CharField(
        max_length=20,
        choices=EvidenceType.choices,
    )

    evidence_file = models.FileField(
        upload_to="election_results/evidence/",
    )

    description = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional description of this evidence.",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):

       if not self.evidence_file:
        raise ValidationError(
            {
                "evidence_file":
                "Evidence file is required."
            }
        )
       
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    class Meta:
        db_table = "supporting_evidence"

        verbose_name = "Supporting Evidence"
        verbose_name_plural = "Supporting Evidence"

        indexes = [
            models.Index(
                fields=["evidence_type"],
                name="evidence_type_idx",
            ),
        ]

        ordering = [
            "-created_at",
        ]

    def __str__(self):
        return (
            f"{self.get_evidence_type_display()} - "
            f"{self.result_submission.polling_unit.name}"
        )


class VerificationStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    VERIFIED = "VERIFIED", "Verified"
    REJECTED = "REJECTED", "Rejected"
    DISPUTED = "DISPUTED", "Disputed"


class Verification(models.Model):
    """
    Represents a review decision made on a ResultSubmission.
    """

    result_submission = models.ForeignKey(
        ResultSubmission,
        on_delete=models.CASCADE,
        related_name="verifications",
    )

    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="verifications",
        help_text="User who performed the verification.",
    )

    status = models.CharField(
        max_length=20,
        choices=VerificationStatus.choices,
        default=VerificationStatus.PENDING,
    )

    comments = models.TextField(
        blank=True,
        help_text="Reviewer's remarks or findings.",
    )

    reviewed_at = models.DateTimeField(
        auto_now_add=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def clean(self):
        if not self.comments and self.status in [
        VerificationStatus.REJECTED,
        VerificationStatus.DISPUTED,
    ]:
            raise ValidationError(
            "Comments are required for rejected or disputed verifications."
        )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    class Meta:
        db_table = "verifications"

        verbose_name = "Verification"
        verbose_name_plural = "Verifications"

        indexes = [
            models.Index(
                fields=["status"],
                name="verification_status_idx",
            ),
        
            models.Index(
                fields=["reviewed_at"],
                name="ver_review_idx",
            ),
        ]

        ordering = [
            "-reviewed_at",
        ]

    def __str__(self):
        return (
            f"{self.get_status_display()} "
            f"by {self.reviewer}"
        )