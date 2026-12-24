
from rest_framework import serializers
from .models import Analysis, SkillMatch, Recommendation


class SkillMatchSerializer(serializers.ModelSerializer):

    class Meta:
        model = SkillMatch
        fields = '__all__'


class RecommendationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Recommendation
        fields = '__all__'


class AnalysisSerializer(serializers.ModelSerializer):

    skill_matches = SkillMatchSerializer(
        many=True,
        read_only=True
    )

    recommendations = RecommendationSerializer(
        many=True,
        read_only=True
    )

    resume_title = serializers.CharField(
        source='resume.title',
        read_only=True
    )

    job_title = serializers.CharField(
        source='job.title',
        read_only=True
    )

    class Meta:
        model = Analysis
        fields = [
            'id',
            'resume',
            'resume_title',
            'job',
            'job_title',
            'status',
            'overall_score',
            'score_breakdown',
            'summary',
            'skill_matches',
            'recommendations',
            'created_at',
            'completed_at',
        ]

        read_only_fields = fields
