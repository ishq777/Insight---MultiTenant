
from .models import ResponseGroup
from .serializers import ResponseGroupSerializer
from rest_framework import viewsets
from accounts.permissions import IsTenant
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model

User = get_user_model()

class ResponseGroupView(viewsets.ModelViewSet):

    permission_classes = [IsTenant, IsAuthenticated]
    
    queryset = ResponseGroup.objects.all()
    serializer_class = ResponseGroupSerializer
