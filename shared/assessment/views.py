from django.shortcuts import get_object_or_404
from django_tenants.utils import get_public_schema_name, schema_context
from rest_framework import viewsets
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsAdmin, IsTenant

from .models import Assessment
from .serializers import AssessmentSerializer



class AdminAssessmentViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated, IsAdmin]

    queryset = Assessment.objects.all()
    
    serializer_class = AssessmentSerializer



class TenantAssessmentViewSet(ReadOnlyModelViewSet):

    serializer_class = AssessmentSerializer
    permission_classes = [IsAuthenticated, IsTenant]

    def list(self, request, *args, **kwargs):

        with schema_context(get_public_schema_name()):
            queryset = list(
                Assessment.objects.all().order_by("title")
            )

            serializer = self.get_serializer(
                queryset,
                many=True
            )

        return Response(serializer.data)