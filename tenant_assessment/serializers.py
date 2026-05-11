from rest_framework import serializers

from .models import TenantAssessment


class TenantAssessmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TenantAssessment
        fields = [
            "id",
            "source_uuid",
            "source_version",
            "copied_from_public",
            "title",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields
