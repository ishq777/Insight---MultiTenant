from .models import Assessment
from .serializers import AssessmentSerializer
from rest_framework import viewsets
from django.contrib.auth import get_user_model
from rest_framework.permissions import BasePermission, IsAuthenticated



User = get_user_model()



class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin

class IsTenant(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin 


class AdminAssessmentViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated, IsAdmin]

    queryset = Assessment.objects.all()
    
    serializer_class = AssessmentSerializer



class TenantAssessmentViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated, IsTenant]

    queryset = Assessment.objects.all()
    
    serializer_class = AssessmentSerializer