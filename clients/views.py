from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import (
    BasePermission,
    IsAuthenticated
)
from rest_framework.exceptions import NotFound
from django.contrib.auth import get_user_model

from .serializers import (
    ClientCreateSerializer,
    ClientViewSerializer
)

from .models import Client


User = get_user_model()


# ======================
# PERMISSIONS
# ======================
class IsAdmin(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_admin
        )


# ======================
# LIST CLIENTS
# ======================
class ClientView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdmin
    ]

    def get(self, request):

        clients = Client.objects.filter(
            created_by=request.user
        )

        serializer = ClientViewSerializer(
            clients,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


# ======================
# CREATE CLIENT
# ======================
class ClientCreateView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdmin
    ]

    def post(self, request):

        serializer = ClientCreateSerializer(
            data=request.data,
            context={"request": request}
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


# ======================
# CLIENT DETAIL
# ======================
class ClientDetailView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdmin
    ]

    def get_object(self, pk):

        try:
            return Client.objects.get(
                pk=pk,
                created_by=self.request.user
            )

        except Client.DoesNotExist:

            raise NotFound(
                "Client details not found"
            )

    def get(self, request, pk):

        client = self.get_object(pk)

        serializer = ClientViewSerializer(
            client
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


# ======================
# EDIT CLIENT
# ======================
class ClientEditView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdmin
    ]

    def get_object(self, pk):

        try:
            return Client.objects.get(
                pk=pk,
                created_by=self.request.user
            )

        except Client.DoesNotExist:

            raise NotFound(
                "Client details not found"
            )

    def patch(self, request, pk):

        client = self.get_object(pk)

        serializer = ClientCreateSerializer(
            client,
            data=request.data,
            partial=True,
            context={"request": request}
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_202_ACCEPTED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ======================
# DELETE CLIENT
# ======================
class ClientDeleteView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdmin
    ]

    def get_object(self, pk):

        try:
            return Client.objects.get(
                pk=pk,
                created_by=self.request.user
            )

        except Client.DoesNotExist:

            raise NotFound(
                "Client details not found"
            )

    def delete(self, request, pk):

        client = self.get_object(pk)

        client.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )