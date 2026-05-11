import uuid

from django.db import models

from core.models import BaseModel


class PublicCompetency(BaseModel):
    global_uuid = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )
    version = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title
