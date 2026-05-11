from rest_framework import serializers
from tenants.survey.models import Survey, Recipient, Rater, SurveyQN



class RecipientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Recipient
        fields = "__all__"


class SurveySerializer(serializers.ModelSerializer):

    recipients = RecipientSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Survey
        fields = "__all__"



class RaterSerializer(serializers.ModelSerializer):

    class Meta:
        model = Rater
        fields = "__all__"




class SurveyQNSerializer(serializers.ModelSerializer):

    class Meta:
        model = SurveyQN
        fields = "__all__"

