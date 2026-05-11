from django.urls import path
from .import views


urlpatterns = [

    path('view/all/', views.ClientView.as_view(), name='client-list'),
    path('create/', views.ClientCreateView.as_view(), name='client-create'),
    path('detail/<uuid:pk>/', views.ClientDetailView.as_view(), name='client-detail'),
    path('edit/<uuid:pk>/', views.ClientEditView.as_view(), name='client-edit'),
    path('delete/<uuid:pk>/', views.ClientDeleteView.as_view(), name='client-delete')
]
