from django.db import models
from core.models import BaseModel
from django.contrib.auth import get_user_model



User = get_user_model()

class Industry(BaseModel):

    name = models.CharField(max_length=200)

    created_by = models.ForeignKey(User, on_delete=models.CASCADE,null=True, related_name="industries_created")

    def __str__(self):
        return self.name
    


