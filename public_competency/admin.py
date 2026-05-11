from django.contrib import admin

from .models import PublicCompetency


@admin.register(PublicCompetency)
class PublicCompetencyAdmin(admin.ModelAdmin):
    list_display = ("title", "version", "is_published", "updated_at")
    list_filter = ("is_published",)
    search_fields = ("title", "global_uuid")
