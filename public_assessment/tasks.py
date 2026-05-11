from .services import PublicAssessmentService


def sync_published_assessments_to_all_tenants():
    PublicAssessmentService.sync_all_published()


def sync_published_assessments_to_tenant(tenant_schema_name):
    PublicAssessmentService.sync_published_to_tenant(tenant_schema_name)
