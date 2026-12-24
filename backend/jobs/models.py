
from django.conf import settings
from django.db import models


class Job(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='jobs'
    )

    title = models.CharField(max_length=255)

    company = models.CharField(
        max_length=255,
        blank=True
    )

    description = models.TextField()

    required_skills = models.JSONField(
        default=list,
        blank=True
    )

    preferred_skills = models.JSONField(
        default=list,
        blank=True
    )

    experience_required = models.CharField(
        max_length=100,
        blank=True
    )

    education_required = models.CharField(
        max_length=255,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.title} - {self.company}"

    class Meta:
        ordering = ['-created_at']
