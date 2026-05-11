from rest_framework import serializers
from .models import ResponseType


class ResponseTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = ResponseType
        fields = "__all__"