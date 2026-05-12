from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/', include('accounts.urls')),

    path('clients/', include('clients.urls')),


    # #admin_apps

    path('industry/', include('admin_apps.industry.urls')),
    path("api/", include("core.public_api_urls")),
    path(
        "api/schema/",
        SpectacularAPIView.as_view(urlconf="core.public_api_urls"),
        name="public-schema",
    ),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="public-schema"),
        name="public-swagger-ui",
    ),


]
