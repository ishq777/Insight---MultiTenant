from .models import Questionnaire
from .serializers import (
    CreateQuestionnaireSerializer,
    ViewQNSerializer
)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from accounts.permissions import IsTenant
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count


User = get_user_model()


class QuestionnaireView(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def get(self, request):

        questionnaires = Questionnaire.objects.annotate(
            qn_count=Count('questions')
        )

        serializer = ViewQNSerializer(
            questionnaires,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class CreateQuestionnaireView(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def post(self, request):

        serializer = CreateQuestionnaireSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )