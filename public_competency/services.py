from django.db import transaction

from publishing.services import BaseReplicationService
from tenant_competency.models import TenantCompetency

from .models import PublicCompetency


class CompetencyReplicationService(BaseReplicationService):
    public_model = PublicCompetency
    tenant_model = TenantCompetency
    replicated_fields = ("title", "description")


class PublicCompetencyService:
    @staticmethod
    @transaction.atomic
    def create_competency(**validated_data):
        competency = PublicCompetency.objects.create(**validated_data)
        if competency.is_published:
            CompetencyReplicationService.sync_instance_to_all_tenants(competency)
        return competency

    @staticmethod
    @transaction.atomic
    def update_competency(instance, **validated_data):
        was_published = instance.is_published

        for field_name, value in validated_data.items():
            setattr(instance, field_name, value)

        instance.version += 1
        instance.save()

        if instance.is_published:
            CompetencyReplicationService.sync_instance_to_all_tenants(instance)
        elif was_published:
            CompetencyReplicationService.delete_instance_from_all_tenants(
                instance.global_uuid
            )

        return instance

    @staticmethod
    @transaction.atomic
    def delete_competency(instance):
        source_uuid = instance.global_uuid
        instance.delete()
        CompetencyReplicationService.delete_instance_from_all_tenants(source_uuid)

    @staticmethod
    def sync_all_published():
        CompetencyReplicationService.sync_published_records_to_all_tenants()

    @staticmethod
    def sync_published_to_tenant(tenant_schema_name):
        CompetencyReplicationService.sync_published_records_to_tenant(
            tenant_schema_name
        )
