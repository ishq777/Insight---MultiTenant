from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from accounts.permissions import IsPlatformAdmin
from core.schema_permissions import IsPublicSchemaRoute

from .models import PublicAssessment
from .serializers import PublicAssessmentSerializer
from .services import PublicAssessmentService


class PublicAssessmentViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsPlatformAdmin, IsPublicSchemaRoute]
    queryset = PublicAssessment.objects.all()
    serializer_class = PublicAssessmentSerializer

    def perform_destroy(self, instance):
        PublicAssessmentService.delete_assessment(instance)
