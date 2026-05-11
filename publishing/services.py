from django_tenants.utils import get_public_schema_name, schema_context

from clients.models import Client


class BaseReplicationService:
    public_model = None
    tenant_model = None
    replicated_fields = ()

    @classmethod
    def _public_schema_name(cls):
        return get_public_schema_name()

    @classmethod
    def _tenant_schema_names(cls):
        with schema_context(cls._public_schema_name()):
            return list(
                Client.objects.exclude(
                    schema_name=cls._public_schema_name()
                ).values_list("schema_name", flat=True)
            )

    @classmethod
    def _tenant_payload(cls, public_instance):
        payload = {
            field_name: getattr(public_instance, field_name)
            for field_name in cls.replicated_fields
        }
        payload.update(
            {
                "source_uuid": public_instance.global_uuid,
                "source_version": public_instance.version,
                "copied_from_public": True,
            }
        )
        return payload

    @classmethod
    def sync_instance_to_tenant(cls, tenant_schema_name, public_instance):
        payload = cls._tenant_payload(public_instance)

        with schema_context(tenant_schema_name):
            replica = cls.tenant_model.objects.filter(
                source_uuid=public_instance.global_uuid
            ).first()

            if replica is None:
                return cls.tenant_model.objects.create(**payload), True

            if replica.source_version == public_instance.version:
                return replica, False

            for field_name, value in payload.items():
                setattr(replica, field_name, value)

            replica.save(
                update_fields=[
                    *payload.keys(),
                    "updated_at",
                ]
            )
            return replica, False

    @classmethod
    def sync_instance_to_all_tenants(cls, public_instance, tenant_schema_names=None):
        tenant_schema_names = tenant_schema_names or cls._tenant_schema_names()
        for tenant_schema_name in tenant_schema_names:
            cls.sync_instance_to_tenant(tenant_schema_name, public_instance)

    @classmethod
    def delete_instance_from_tenant(cls, tenant_schema_name, source_uuid):
        with schema_context(tenant_schema_name):
            cls.tenant_model.objects.filter(source_uuid=source_uuid).delete()

    @classmethod
    def delete_instance_from_all_tenants(cls, source_uuid, tenant_schema_names=None):
        tenant_schema_names = tenant_schema_names or cls._tenant_schema_names()
        for tenant_schema_name in tenant_schema_names:
            cls.delete_instance_from_tenant(tenant_schema_name, source_uuid)

    @classmethod
    def sync_published_records_to_tenant(cls, tenant_schema_name):
        with schema_context(cls._public_schema_name()):
            public_records = list(
                cls.public_model.objects.filter(is_published=True).order_by("created_at")
            )

        published_source_uuids = set()
        for public_record in public_records:
            published_source_uuids.add(public_record.global_uuid)
            cls.sync_instance_to_tenant(tenant_schema_name, public_record)

        with schema_context(tenant_schema_name):
            stale_queryset = cls.tenant_model.objects.filter(copied_from_public=True)
            if published_source_uuids:
                stale_queryset = stale_queryset.exclude(
                    source_uuid__in=published_source_uuids
                )
            stale_queryset.delete()

    @classmethod
    def sync_published_records_to_all_tenants(cls):
        for tenant_schema_name in cls._tenant_schema_names():
            cls.sync_published_records_to_tenant(tenant_schema_name)
