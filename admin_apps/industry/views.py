from rest_framework.response import Response
from .models import Industry
from .serializers import IndustrySerializer
from rest_framework import viewsets
from django.contrib.auth import get_user_model
from rest_framework.permissions import BasePermission,  IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

class LoginView(APIView):

    def post(self, request):
        print("URLCONF:", request.urlconf)
        return Response("ok")

User = get_user_model()


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin
  

class IndustryViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated, IsAdmin]

    queryset = Industry.objects.all()
    serializer_class = IndustrySerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)