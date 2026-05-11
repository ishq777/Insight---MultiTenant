from rest_framework import serializers
from .models import RaterCategory


class RaterCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = RaterCategory
        fields = ['name', 'count', 'is_external']