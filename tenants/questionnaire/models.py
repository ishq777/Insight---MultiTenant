from django.db import models
from core.models import BaseModel
from tenants.questions.models import Question
from accounts.models import User
from shared.competency.models import Competency

class Questionnaire(BaseModel):
    
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=50)
    competencies = models.ManyToManyField(Competency)
    questions = models.ManyToManyField(Question)



    def __str__(self):
        return self.title