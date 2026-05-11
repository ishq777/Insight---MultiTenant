from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter


router = DefaultRouter()

router.register(r'modify', views.IndustryViewSet, basename='industry')

urlpatterns = [

    path('', include(router.urls))

]
