from rest_framework import serializers

from .models import PublicCompetency
from .services import PublicCompetencyService


class PublicCompetencySerializer(serializers.ModelSerializer):
    class Meta:
        model = PublicCompetency
        fields = [
            "id",
            "global_uuid",
            "version",
            "title",
            "description",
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
        return PublicCompetencyService.create_competency(**validated_data)

    def update(self, instance, validated_data):
        return PublicCompetencyService.update_competency(instance, **validated_data)
