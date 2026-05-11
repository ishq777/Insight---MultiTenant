from django.db import transaction

from publishing.services import BaseReplicationService
from tenant_assessment.models import TenantAssessment

from .models import PublicAssessment


class AssessmentReplicationService(BaseReplicationService):
    public_model = PublicAssessment
    tenant_model = TenantAssessment
    replicated_fields = ("title",)


class PublicAssessmentService:
    @staticmethod
    @transaction.atomic
    def create_assessment(**validated_data):
        assessment = PublicAssessment.objects.create(**validated_data)
        if assessment.is_published:
            AssessmentReplicationService.sync_instance_to_all_tenants(assessment)
        return assessment

    @staticmethod
    @transaction.atomic
    def update_assessment(instance, **validated_data):
        was_published = instance.is_published

        for field_name, value in validated_data.items():
            setattr(instance, field_name, value)

        instance.version += 1
        instance.save()

        if instance.is_published:
            AssessmentReplicationService.sync_instance_to_all_tenants(instance)
        elif was_published:
            AssessmentReplicationService.delete_instance_from_all_tenants(
                instance.global_uuid
            )

        return instance

    @staticmethod
    @transaction.atomic
    def delete_assessment(instance):
        source_uuid = instance.global_uuid
        instance.delete()
        AssessmentReplicationService.delete_instance_from_all_tenants(source_uuid)

    @staticmethod
    def sync_all_published():
        AssessmentReplicationService.sync_published_records_to_all_tenants()

    @staticmethod
    def sync_published_to_tenant(tenant_schema_name):
        AssessmentReplicationService.sync_published_records_to_tenant(
            tenant_schema_name
        )
