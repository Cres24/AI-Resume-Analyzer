
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Analysis
from .serializers import AnalysisSerializer


class AnalysisViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = AnalysisSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Analysis.objects
            .filter(user=self.request.user)
            .select_related('resume', 'job')
            .prefetch_related(
                'skill_matches',
                'recommendations'
            )
        )
