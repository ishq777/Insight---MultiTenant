from django.db import models
from core.models import BaseModel
from tenant_competency.models import TenantCompetency
from django.core.exceptions import ValidationError


class Question(BaseModel):

    INPUT_TYPES = (
        ("FILE", "File"),
        ("TEXT", "Text"),
    )

    competency = models.ForeignKey(
        TenantCompetency,
        on_delete=models.CASCADE,
        related_name="questions",
    )


    input_type = models.CharField(max_length=10,choices=INPUT_TYPES)

    uploaded_file = models.FileField(upload_to='uploads/', null=True, blank=True)
    text_input = models.CharField(max_length=255, null=True, blank=True)

    def clean(self):
        if self.input_type == "FILE" and not self.uploaded_file:
            raise ValidationError("File required")
        if self.input_type == "TEXT" and not self.text_input:
            raise ValidationError("Text required")
