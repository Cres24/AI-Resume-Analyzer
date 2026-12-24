
from pathlib import PurePath
from zipfile import ZipFile, BadZipFile

from django.core.exceptions import ValidationError as DjangoValidationError

from rest_framework import serializers

from .models import Resume, ResumeProfile
from .services import extract_resume_text


class ResumeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resume

        fields = [
            "id",
            "title",
            "file",
            "file_type",
            "extracted_text",
            "uploaded_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "file_type",
            "extracted_text",
            "uploaded_at",
            "updated_at",
        ]

    def validate_file(self, uploaded_file):

        # Maximum file size: 5 MB
        max_size = 5 * 1024 * 1024

        if uploaded_file.size > max_size:
            raise serializers.ValidationError(
                "Resume file cannot exceed 5 MB."
            )

        extension = PurePath(uploaded_file.name).suffix.lower()

        if extension not in [".pdf", ".docx"]:
            raise serializers.ValidationError(
                "Only PDF and DOCX files are supported."
            )

        uploaded_file.seek(0)
        file_header = uploaded_file.read(8)
        uploaded_file.seek(0)

        # Basic file signature validation
        if extension == ".pdf":
            if not file_header.startswith(b"%PDF-"):
                raise serializers.ValidationError(
                    "The uploaded file is not a valid PDF."
                )

        elif extension == ".docx":
            if not file_header.startswith(b"PK"):
                raise serializers.ValidationError(
                    "The uploaded file is not a valid DOCX."
                )

            try:
                with ZipFile(uploaded_file) as archive:
                    required_files = [
                        "[Content_Types].xml",
                        "word/document.xml",
                    ]

                    if not all(
                        name in archive.namelist()
                        for name in required_files
                    ):
                        raise serializers.ValidationError(
                            "The uploaded DOCX file is invalid."
                        )

            except (BadZipFile, OSError):
                raise serializers.ValidationError(
                    "The uploaded DOCX file is corrupted."
                )

            finally:
                uploaded_file.seek(0)

        return uploaded_file

    def create(self, validated_data):

        uploaded_file = validated_data["file"]

        extension = PurePath(uploaded_file.name).suffix.lower()
        file_type = extension.lstrip(".")

        try:
            extracted_text = extract_resume_text(
                uploaded_file,
                file_type
            )

        except Exception as error:
            raise serializers.ValidationError({
                "file": (
                    "Unable to extract text from this resume. "
                    "Please upload a valid, readable PDF or DOCX file."
                )
            }) from error

        resume = Resume.objects.create(
            **validated_data,
            file_type=file_type,
            extracted_text=extracted_text
        )

        return resume

    def update(self, instance, validated_data):

        uploaded_file = validated_data.get("file")

        if uploaded_file:
            extension = PurePath(uploaded_file.name).suffix.lower()
            file_type = extension.lstrip(".")

            try:
                extracted_text = extract_resume_text(
                    uploaded_file,
                    file_type
                )

            except Exception as error:
                raise serializers.ValidationError({
                    "file": "Unable to extract text from this file."
                }) from error

            instance.file_type = file_type
            instance.extracted_text = extracted_text

        for attribute, value in validated_data.items():
            setattr(instance, attribute, value)

        instance.save()

        return instance


class ResumeProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = ResumeProfile

        fields = [
            "id",
            "resume",
            "full_name",
            "email",
            "phone",
            "professional_summary",
            "skills",
            "education",
            "experience",
            "projects",
            "certifications",
            "extracted_at",
        ]

        read_only_fields = [
            "id",
            "extracted_at",
        ]
