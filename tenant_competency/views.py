from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ReadOnlyModelViewSet

from accounts.permissions import IsTenantAdmin
from core.schema_permissions import IsTenantSchemaRoute

from .models import TenantCompetency
from .serializers import TenantCompetencySerializer


class TenantCompetencyViewSet(ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated, IsTenantAdmin, IsTenantSchemaRoute]
    queryset = TenantCompetency.objects.all().order_by("title")
    serializer_class = TenantCompetencySerializer
