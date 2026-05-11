from django.db import models

from core.models import BaseModel


class TenantCompetency(BaseModel):
    source_uuid = models.UUIDField(unique=True, db_index=True)
    source_version = models.PositiveIntegerField(default=1)
    copied_from_public = models.BooleanField(default=True)
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title
