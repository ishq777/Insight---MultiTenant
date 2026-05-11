from django.db import models
from core.models import BaseModel



class RaterCategory(BaseModel):

    name = models.CharField(max_length=50)   
    count = models.IntegerField()

    is_external = models.BooleanField(default=False)
    #order = models.IntegerField()

    def __str__(self):
        return self.name