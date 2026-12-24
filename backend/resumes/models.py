
from django.conf import settings
from django.db import models


class Resume(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="resumes"
    )

    title = models.CharField(max_length=255)

    file = models.FileField(
        upload_to="resumes/%Y/%m/"
    )

    extracted_text = models.TextField(
        blank=True,
        null=True
    )

    file_type = models.CharField(
        max_length=20,
        blank=True
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-uploaded_at"]
        verbose_name = "Resume"
        verbose_name_plural = "Resumes"

    def __str__(self):
        return f"{self.title} - {self.user.username}"


class ResumeProfile(models.Model):
    resume = models.OneToOneField(
        Resume,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    full_name = models.CharField(
        max_length=255,
        blank=True
    )

    email = models.EmailField(
        blank=True
    )

    phone = models.CharField(
        max_length=30,
        blank=True
    )

    professional_summary = models.TextField(
        blank=True
    )

    skills = models.JSONField(
        default=list,
        blank=True
    )

    education = models.JSONField(
        default=list,
        blank=True
    )

    experience = models.JSONField(
        default=list,
        blank=True
    )

    projects = models.JSONField(
        default=list,
        blank=True
    )

    certifications = models.JSONField(
        default=list,
        blank=True
    )

    extracted_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Resume Profile"
        verbose_name_plural = "Resume Profiles"

    def __str__(self):
        return f"Profile - {self.resume.title}"
