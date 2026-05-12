from django.urls import include, path


urlpatterns = [
    path("assessments/", include("public_assessment.urls")),
    path("competencies/", include("public_competency.urls")),
]
