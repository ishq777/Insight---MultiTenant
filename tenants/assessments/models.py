from django.db import models
from core.models import BaseModel
from django.contrib.auth import get_user_model

User = get_user_model()


class Assessment(BaseModel):

    title = models.CharField(max_length=60)

    def __str__(self):
        return self.title
    