from django.contrib import admin

from .models import TenantAssessment


@admin.register(TenantAssessment)
class TenantAssessmentAdmin(admin.ModelAdmin):
    list_display = ("title", "source_version", "copied_from_public", "updated_at")
    search_fields = ("title", "source_uuid")
