from django.db import models
from core.models import BaseModel
from tenants.questions.models import Question
from accounts.models import User
from tenant_competency.models import TenantCompetency

class Questionnaire(BaseModel):
    
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=50)
    competencies = models.ManyToManyField(TenantCompetency)
    questions = models.ManyToManyField(Question)



    def __str__(self):
        return self.title
