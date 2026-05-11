from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework.permissions import BasePermission
from rest_framework.exceptions import NotFound
from .serializers import AdminCreateSerializer, UserSerializer, LoginSerializer
from rest_framework.permissions import IsAuthenticated


User = get_user_model()



class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin



class AdminView(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def get(self, request):
        admins = User.objects.filter(is_admin=True)
        serializer = UserSerializer(admins, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)




class AdminCreateView(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def post(self, request):
        serializer = AdminCreateSerializer(
            data=request.data,
            context={"request": request}
        )

        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


class AdminDetailView(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def get_object(self,pk):
        try:
            return User.objects.get(pk=pk, is_admin=True)
        except User.DoesNotExist:
            raise NotFound('Admin details not found')
    
    def get(self, request, pk):
        admin = self.get_object(pk=pk)
        serializer = AdminCreateSerializer(admin)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AdminEditView(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def get_object(self,pk):
        try:
            return User.objects.get(pk=pk, is_admin=True)
        except User.DoesNotExist:
            raise NotFound('Admin details not found')
    
    def patch(self, request, pk):
        admin = self.get_object(pk)
        serializer = AdminCreateSerializer(admin, data=request.data, partial=True,context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




class AdminDeleteView(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def get_object(self,pk):
        try:
            return User.objects.get(pk=pk, is_admin=True)
        except User.DoesNotExist:
            raise NotFound('Admin details not found')
        
    def delete(self, request, pk):
        admin = self.get_object(pk)
        admin.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)