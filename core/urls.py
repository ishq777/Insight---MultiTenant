from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("api/", include("core.tenant_api_urls")),
    path(
        "api/schema/",
        SpectacularAPIView.as_view(urlconf="core.tenant_api_urls"),
        name="tenant-schema",
    ),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="tenant-schema"),
        name="tenant-swagger-ui",
    ),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

