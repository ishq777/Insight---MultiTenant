from .services import PublicCompetencyService


def sync_published_competencies_to_all_tenants():
    PublicCompetencyService.sync_all_published()


def sync_published_competencies_to_tenant(tenant_schema_name):
    PublicCompetencyService.sync_published_to_tenant(tenant_schema_name)
