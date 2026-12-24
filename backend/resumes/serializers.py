
from rest_framework import serializers
from .models import Resume, ResumeProfile


class ResumeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resume
        fields = [
            'id',
            'title',
            'file',
            'file_type',
            'extracted_text',
            'uploaded_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'file_type',
            'extracted_text',
            'uploaded_at',
            'updated_at',
        ]

    def validate_file(self, value):
        allowed_extensions = ['.pdf', '.docx']

        filename = value.name.lower()

        if not any(
            filename.endswith(ext)
            for ext in allowed_extensions
        ):
            raise serializers.ValidationError(
                "Only PDF and DOCX files are allowed."
            )

        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "File size must not exceed 5 MB."
            )

        return value

    def create(self, validated_data):
        file = validated_data.get('file')

        if file:
            filename = file.name.lower()

            if filename.endswith('.pdf'):
                validated_data['file_type'] = 'PDF'
            elif filename.endswith('.docx'):
                validated_data['file_type'] = 'DOCX'

        return super().create(validated_data)


class ResumeProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = ResumeProfile
        fields = '__all__'
        read_only_fields = ['id', 'extracted_at']
