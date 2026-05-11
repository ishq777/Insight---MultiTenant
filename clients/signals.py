from django.dispatch import receiver
from django_tenants.signals import post_schema_sync
from django_tenants.utils import get_public_schema_name

from public_assessment.tasks import sync_published_assessments_to_tenant
from public_competency.tasks import sync_published_competencies_to_tenant


@receiver(post_schema_sync)
def bootstrap_published_master_data(sender, tenant, **kwargs):
    if tenant.schema_name == get_public_schema_name():
        return

    sync_published_assessments_to_tenant(tenant.schema_name)
    sync_published_competencies_to_tenant(tenant.schema_name)
