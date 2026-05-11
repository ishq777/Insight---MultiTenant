from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.conf.urls.static import static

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
    path('admin/', admin.site.urls),

    path('accounts/', include('accounts.urls')),

    path('clients/', include('clients.urls')),


    #admin_apps

    path('industry/', include('admin_apps.industry.urls')),



    # shared
    path("api/competency/", include("shared.competency.urls")),

    path("api/assessment/", include("shared.assessment.urls")),


    # #swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0)),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)