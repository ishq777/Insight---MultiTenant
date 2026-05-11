from rest_framework import serializers

from .models import PublicAssessment
from .services import PublicAssessmentService


class PublicAssessmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PublicAssessment
        fields = [
            "id",
            "global_uuid",
            "version",
            "title",
            "is_published",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "global_uuid",
            "version",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        return PublicAssessmentService.create_assessment(**validated_data)

    def update(self, instance, validated_data):
        return PublicAssessmentService.update_assessment(instance, **validated_data)
