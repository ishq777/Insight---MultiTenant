
from django_tenants.utils import (
    schema_context,
    get_public_schema_name,
)

from .models import Assessment


def inject_default_assessments(tenant):

    # READ FROM PUBLIC SCHEMA
    with schema_context(get_public_schema_name()):

        assessment_data = list(
            Assessment.objects.values(
                "title",
            )
        )

    # WRITE INTO TENANT SCHEMA
    with schema_context(tenant.schema_name):

        objs = [
            Assessment(**data)
            for data in assessment_data
        ]

        Assessment.objects.bulk_create(objs)