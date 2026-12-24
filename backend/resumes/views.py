from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

from .models import Resume
from .serializers import ResumeSerializer
from .services import extract_and_save_resume_profile


class ResumeViewSet(viewsets.ModelViewSet):

    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    parser_classes = [
        MultiPartParser,
        FormParser,
    ]

    def get_queryset(self):
        return Resume.objects.filter(
            user=self.request.user
        ).order_by("-uploaded_at")

    def perform_create(self, serializer):
        resume = serializer.save(user=self.request.user)

        try:
            extract_and_save_resume_profile(resume)

        except Exception as error:
            # Keep the uploaded resume even if AI extraction fails.
            print(
                f"Gemini extraction failed for Resume {resume.id}: {error}"
            )