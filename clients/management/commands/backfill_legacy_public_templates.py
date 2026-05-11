from django.core.management.base import BaseCommand
from django.db import connection
from django_tenants.utils import get_public_schema_name, schema_context

from public_assessment.models import PublicAssessment
from public_competency.models import PublicCompetency


class Command(BaseCommand):
    help = (
        "Backfill legacy shared assessment/competency rows into the new public "
        "template tables."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--publish",
            action="store_true",
            help="Mark imported rows as published and ready for tenant sync.",
        )

    def handle(self, *args, **options):
        should_publish = options["publish"]

        with schema_context(get_public_schema_name()):
            assessment_count = self._backfill_assessments(should_publish)
            competency_count = self._backfill_competencies(should_publish)

        self.stdout.write(
            self.style.SUCCESS(
                "Legacy public templates imported: "
                f"{assessment_count} assessments, {competency_count} competencies."
            )
        )

    def _table_exists(self, table_name):
        with connection.cursor() as cursor:
            cursor.execute("SELECT to_regclass(%s)", [table_name])
            return cursor.fetchone()[0] is not None

    def _backfill_assessments(self, should_publish):
        table_name = "assessment_assessment"
        if not self._table_exists(table_name):
            return 0

        with connection.cursor() as cursor:
            cursor.execute(f"SELECT id, title FROM {table_name}")
            rows = cursor.fetchall()

        for legacy_id, title in rows:
            PublicAssessment.objects.update_or_create(
                global_uuid=legacy_id,
                defaults={
                    "title": title,
                    "version": 1,
                    "is_published": should_publish,
                },
            )

        return len(rows)

    def _backfill_competencies(self, should_publish):
        table_name = "competency_competency"
        if not self._table_exists(table_name):
            return 0

        with connection.cursor() as cursor:
            cursor.execute(f"SELECT id, title, description FROM {table_name}")
            rows = cursor.fetchall()

        for legacy_id, title, description in rows:
            PublicCompetency.objects.update_or_create(
                global_uuid=legacy_id,
                defaults={
                    "title": title,
                    "description": description,
                    "version": 1,
                    "is_published": should_publish,
                },
            )

        return len(rows)
