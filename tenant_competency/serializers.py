from rest_framework import serializers

from .models import TenantCompetency


class TenantCompetencySerializer(serializers.ModelSerializer):
    class Meta:
        model = TenantCompetency
        fields = [
            "id",
            "source_uuid",
            "source_version",
            "copied_from_public",
            "title",
            "description",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields
