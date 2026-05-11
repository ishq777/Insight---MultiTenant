from django.shortcuts import render
from .models import ResponseType
from .serializers import ResponseTypeSerializer
from rest_framework import viewsets
from accounts.permissions import IsTenant
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model

User = get_user_model()

class ResponseTypeView(viewsets.ModelViewSet):

    permission_classes = [IsTenant, IsAuthenticated]
    
    queryset = ResponseType.objects.all()
    serializer_class = ResponseTypeSerializer
