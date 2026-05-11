from rest_framework import serializers
from .models import Industry


class IndustrySerializer(serializers.ModelSerializer):

    class Meta:
        model = Industry
        fields = ['id','name']
        read_only_fields = ['id','created_by']


        # to get back our own custom json response
        def create(self, validated_data):
            request = self.context['request']
            return Industry.objects.create(created_by=request.user, **validated_data)
        