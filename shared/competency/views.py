from django_tenants.utils import get_public_schema_name, schema_context
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsAdmin, IsTenant

from .models import Competency
from .serializers import CompetencySerializer



class AdminCompetencyViewSet(ModelViewSet):

    permission_classes = [IsAuthenticated,IsAdmin]


    queryset = Competency.objects.all()
    serializer_class = CompetencySerializer



class TenantCompetencyViewSet(ReadOnlyModelViewSet):

    permission_classes = [IsAuthenticated, IsTenant]

    serializer_class = CompetencySerializer

    def get_queryset(self):
        with schema_context(get_public_schema_name()):
            return Competency.objects.all().order_by("title")