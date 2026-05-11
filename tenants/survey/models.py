from django.db import models
from core.models import BaseModel
from tenants.questionnaire.models import Questionnaire



class Survey(BaseModel):

    title = models.CharField(max_length=50)
    
    description = models.CharField(max_length=255)

    end_date = models.DateField()

    client_contact = models.CharField(max_length=50)

    reminder_frequency = models.IntegerField(default=1)

    is_draft = models.BooleanField(default=True)



class Recipient(BaseModel):

    survey = models.ForeignKey(
        Survey,
        on_delete=models.CASCADE,
        related_name='recipients'
    )

    emp_id = models.CharField(max_length=20,null=True,blank=True)
    name = models.CharField(max_length=50, blank=True)
    email = models.EmailField(max_length=254, blank=True)
    rater_contact = models.CharField(max_length=20, blank=True)
    ratee_designation = models.CharField(max_length=50, blank=True)
    ratee_department = models.CharField(max_length=50, blank=True)


    def __str__(self):
     return self.name or "No Name"
    
    def contact_details(self):
        return f"{self.email or 'NA'} {self.rater_contact or 'NA'}"



class Rater(BaseModel):

    recipient = models.ForeignKey(
        Recipient,
        on_delete=models.CASCADE,
        related_name='raters'
    )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=20, null=True, blank=True)

    relationship = models.CharField(max_length=50)  # Self, Peers, etc

    def __str__(self):
        return self.name

class SurveyQN(BaseModel):

    survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name='survey_questionnaires')

    questionnaire = models.ForeignKey(Questionnaire, on_delete=models.CASCADE)

    is_active = models.BooleanField(default=True)

