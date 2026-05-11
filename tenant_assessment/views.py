from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ReadOnlyModelViewSet

from accounts.permissions import IsTenantAdmin

from .models import TenantAssessment
from .serializers import TenantAssessmentSerializer


class TenantAssessmentViewSet(ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated, IsTenantAdmin]
    queryset = TenantAssessment.objects.all().order_by("title")
    serializer_class = TenantAssessmentSerializer
