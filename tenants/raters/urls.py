from django.urls import path
from .views import ViewRaters, CreateRater


urlpatterns = [
    
    path('view/', ViewRaters.as_view()),
    path('create/', CreateRater.as_view()),

]