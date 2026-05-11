from django.contrib import admin

from .models import PublicAssessment


@admin.register(PublicAssessment)
class PublicAssessmentAdmin(admin.ModelAdmin):
    list_display = ("title", "version", "is_published", "updated_at")
    list_filter = ("is_published",)
    search_fields = ("title", "global_uuid")
