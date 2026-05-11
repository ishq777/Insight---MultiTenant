from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/', include('accounts.urls')),

    path('clients/', include('clients.urls')),


    # #admin_apps

    path('industry/', include('admin_apps.industry.urls')),


]
