from django.urls import include, path


urlpatterns = [
    path("questions/", include("tenants.questions.urls")),
    path("questionnaires/", include("tenants.questionnaire.urls")),
    path("surveys/", include("tenants.survey.urls")),
    path("raters/", include("tenants.raters.urls")),
    path("response_group/", include("tenants.response_group.urls")),
    path("response_type/", include("tenants.response_type.urls")),
    path("assessments/", include("tenant_assessment.urls")),
    path("competencies/", include("tenant_competency.urls")),
]
