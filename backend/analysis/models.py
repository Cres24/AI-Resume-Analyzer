
from django.conf import settings
from django.db import models


class Analysis(models.Model):

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="analyses"
    )

    resume = models.ForeignKey(
        "resumes.Resume",
        on_delete=models.CASCADE,
        related_name="analyses"
    )

    job = models.ForeignKey(
        "jobs.Job",
        on_delete=models.CASCADE,
        related_name="analyses"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    overall_score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    score_breakdown = models.JSONField(
        default=dict,
        blank=True
    )

    summary = models.TextField(
        blank=True
    )

    error_message = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Analysis"
        verbose_name_plural = "Analyses"

    def __str__(self):
        return f"Analysis: {self.resume.title} - {self.job.title}"


class SkillMatch(models.Model):

    class MatchStatus(models.TextChoices):
        MATCHED = "matched", "Matched"
        PARTIAL = "partial", "Partially Matched"
        MISSING = "missing", "Missing"

    analysis = models.ForeignKey(
        Analysis,
        on_delete=models.CASCADE,
        related_name="skill_matches"
    )

    skill = models.CharField(
        max_length=150
    )

    status = models.CharField(
        max_length=20,
        choices=MatchStatus.choices
    )

    evidence = models.TextField(
        blank=True
    )

    class Meta:
        ordering = ["skill"]
        verbose_name = "Skill Match"
        verbose_name_plural = "Skill Matches"

    def __str__(self):
        return f"{self.skill} - {self.get_status_display()}"


class Recommendation(models.Model):

    class Category(models.TextChoices):
        SKILL = "skill", "Skill Improvement"
        RESUME = "resume", "Resume Improvement"
        PROJECT = "project", "Project Suggestion"
        CAREER = "career", "Career Guidance"

    analysis = models.ForeignKey(
        Analysis,
        on_delete=models.CASCADE,
        related_name="recommendations"
    )

    category = models.CharField(
        max_length=20,
        choices=Category.choices
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["created_at"]
        verbose_name = "Recommendation"
        verbose_name_plural = "Recommendations"

    def __str__(self):
        return self.title
