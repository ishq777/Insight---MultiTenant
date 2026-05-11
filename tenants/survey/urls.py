# urls.py

from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    SurveyViewSet,
    RecipientExcelUploadView,
    AttachQuestionnaireView,
    FinalizeSurveyView
)

router = DefaultRouter()

router.register(
    "survey",
    SurveyViewSet,
    basename="survey"
)

urlpatterns = [

    path(
        "",
        include(router.urls)
    ),

    path(
        "survey/recipient-upload/",
        RecipientExcelUploadView.as_view(),
        name="recipient-upload"
    ),

    path(
        "survey/attach-questionnaire/",
        AttachQuestionnaireView.as_view(),
        name="attach-questionnaire"
    ),

    path(
        "survey/finalize/",
        FinalizeSurveyView.as_view(),
        name="finalize-survey"
    ),
]