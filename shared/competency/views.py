from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Competency
from .serializers import CompetencySerializer
from accounts.permissions import (IsAdmin,IsTenant)



class AdminCompetencyViewSet(ModelViewSet):

    permission_classes = [IsAuthenticated,IsAdmin]


    queryset = Competency.objects.all()
    serializer_class = CompetencySerializer



class TenantCompetencyViewSet(ReadOnlyModelViewSet):

    permission_classes = [IsAuthenticated,IsTenant]

    queryset = Competency.objects.all()
    serializer_class = CompetencySerializer


