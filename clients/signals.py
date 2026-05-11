from django.dispatch import receiver
from django_tenants.signals import schema_migrated

from shared.competency.services import inject_default_competencies
from shared.assessment.services import inject_default_assessments


@receiver(schema_migrated)
def setup_tenant(sender, schema_name, **kwargs):

    from clients.models import Client

    tenant = Client.objects.get(schema_name=schema_name)

    inject_default_competencies(tenant)
    inject_default_assessments(tenant)