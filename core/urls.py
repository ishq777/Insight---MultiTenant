from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.conf.urls.static import static


#modern UI swagger
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView



schema_view = get_schema_view(
    openapi.Info(
        title="Client API",
        default_version='v1',
        description="API documentation for Clients project",
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)


urlpatterns = [



    path("api/questions/", include("tenants.questions.urls")),

    path("api/questionnaires/", include("tenants.questionnaire.urls")),

    path("api/surveys/", include("tenants.survey.urls")),

    path("api/raters/", include("tenants.raters.urls")),

    path("api/response_group/", include("tenants.response_group.urls")),

    path("api/response_type/", include("tenants.response_type.urls")),


    path("api/assessments/", include("shared.assessment.urls")),
    path("api/competencies/", include("shared.competency.urls")),




    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # old swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0)),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

