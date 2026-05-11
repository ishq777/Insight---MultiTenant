from django_tenants.utils import (
    schema_context,
    get_public_schema_name,
)

from .models import Competency


def inject_default_competencies(tenant):

    # READ FROM PUBLIC
    with schema_context(get_public_schema_name()):

        competencies = list(
            Competency.objects.all().values(
                "title",
                "description",
            )
        )

    # WRITE INTO TENANT
    with schema_context(tenant.schema_name):

        for competency in competencies:

            Competency.objects.create(
                **competency
            )