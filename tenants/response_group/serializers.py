from rest_framework import serializers
from .models import ResponseGroup


class ResponseGroupSerializer(serializers.ModelSerializer):

    class Meta:
        model = ResponseGroup
        fields = "__all__"