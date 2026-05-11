from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, viewsets
from django.contrib.auth import get_user_model
from rest_framework.permissions import BasePermission
from rest_framework.permissions import IsAuthenticated

from .models import RaterCategory
from .serializers import RaterCategorySerializer


User = get_user_model()

class IsTenant(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_tenant
    


class ViewRaters(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def get(self,request):

        raters = RaterCategory.objects.all()
        serializer = RaterCategorySerializer(raters, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class CreateRater(APIView):

    permission_classes = [IsAuthenticated, IsTenant]

    def post(self,request):

        serializer = RaterCategorySerializer(data=request.data, context={"request":request})

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


