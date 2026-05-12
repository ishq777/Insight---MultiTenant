from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from accounts.permissions import IsPlatformAdmin
from core.schema_permissions import IsPublicSchemaRoute

from .models import PublicCompetency
from .serializers import PublicCompetencySerializer
from .services import PublicCompetencyService


class PublicCompetencyViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsPlatformAdmin, IsPublicSchemaRoute]
    queryset = PublicCompetency.objects.all()
    serializer_class = PublicCompetencySerializer

    def perform_destroy(self, instance):
        PublicCompetencyService.delete_competency(instance)
