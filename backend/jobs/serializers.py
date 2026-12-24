
from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):

    class Meta:
        model = Job
        fields = [
            'id',
            'title',
            'company',
            'description',
            'required_skills',
            'preferred_skills',
            'experience_required',
            'education_required',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def validate_required_skills(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError(
                "Required skills must be a list."
            )

        return value

    def validate_preferred_skills(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError(
                "Preferred skills must be a list."
            )

        return value
