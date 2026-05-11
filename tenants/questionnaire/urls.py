from django.urls import path
from django.urls import path
from .views import (
    QuestionnaireView,
    CreateQuestionnaireView,
)

urlpatterns = [

    # list all questionnaires
    path("view/",QuestionnaireView.as_view(),name="questionnaire-list"),

    # create questionnaire
    path("create/",CreateQuestionnaireView.as_view(),name="questionnaire-create" ),
]