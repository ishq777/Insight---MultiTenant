from django.core.management.base import BaseCommand

from public_assessment.tasks import (
    sync_published_assessments_to_all_tenants,
    sync_published_assessments_to_tenant,
)
from public_competency.tasks import (
    sync_published_competencies_to_all_tenants,
    sync_published_competencies_to_tenant,
)


class Command(BaseCommand):
    help = "Sync published public assessments and competencies into tenant schemas."

    def add_arguments(self, parser):
        parser.add_argument(
            "--schema",
            dest="schema_name",
            help="Only sync a single tenant schema.",
        )

    def handle(self, *args, **options):
        schema_name = options.get("schema_name")

        if schema_name:
            sync_published_assessments_to_tenant(schema_name)
            sync_published_competencies_to_tenant(schema_name)
            self.stdout.write(
                self.style.SUCCESS(
                    f"Published templates synced into tenant schema '{schema_name}'."
                )
            )
            return

        sync_published_assessments_to_all_tenants()
        sync_published_competencies_to_all_tenants()
        self.stdout.write(
            self.style.SUCCESS("Published templates synced into all tenant schemas.")
        )
