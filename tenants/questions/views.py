from django.shortcuts import render
from .models import Question
from shared.competency.models import Competency
from .serializers import QuestionSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework.permissions import BasePermission
from rest_framework.exceptions import NotFound
from rest_framework.permissions import IsAuthenticated



User = get_user_model()

class IsTenant(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_tenant



class QuestionCreateView(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def get_competency(self, pk):
        try:
            return Competency.objects.get(pk=pk)
        except Competency.DoesNotExist:
            raise NotFound("Competency not found")

    def post(self, request, pk):

        competency = self.get_competency(pk)

        serializer = QuestionSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(competency=competency)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    


class QuestionView(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def get_competency(self, pk):
        try:
            return Competency.objects.get(pk=pk)
        except Competency.DoesNotExist:
            raise NotFound("Competency not found")

    def get(self, request, pk):

        competency = self.get_competency(pk)

        questions = Question.objects.filter(
            competency=competency
        )

        serializer = QuestionSerializer(
            questions,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
    


class QuestionModifyView(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def get_object(self, pk, question_id):

        try:
            return Question.objects.get(
                pk=question_id,
                competency_id=pk
            )

        except Question.DoesNotExist:
            raise NotFound("Question not found")

    def patch(self, request, pk, question_id):

        question = self.get_object(pk, question_id)

        serializer = QuestionSerializer(
            question,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )