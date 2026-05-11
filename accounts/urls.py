from django.urls import path, include
from .import views


urlpatterns = [
    
    path('login/', views.LoginView.as_view(), name='login'),
    path('admin/view/', views.AdminView.as_view(), name='admin_view'),
    path('admin/create/', views.AdminCreateView.as_view(), name='admin_create'),
    path('admin/detail/view/<uuid:pk>/', views.AdminDetailView.as_view(), name='admin_detail'),
    path('admin/edit/<uuid:pk>/', views.AdminEditView.as_view(), name='admin_edit'),
    path('admin/delete/<uuid:pk>/', views.AdminDeleteView.as_view(), name='admin_delete'),

]