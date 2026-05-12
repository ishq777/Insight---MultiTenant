from rest_framework import serializers
from .models import Question

class QuestionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Question
        exclude = ['competency']

    def validate(self, data):

        input_type = data.get("input_type")

        if input_type == "FILE" and not data.get("uploaded_file"):
            raise serializers.ValidationError("File required")

        if input_type == "TEXT" and not data.get("text_input"):
            raise serializers.ValidationError("Text required")

        return data
