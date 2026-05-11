from rest_framework import serializers
from tenant_competency.models import TenantCompetency
from .models import Questionnaire
from tenants.questions.models import Question 




class CreateQuestionnaireSerializer(serializers.ModelSerializer):

    competencies = serializers.PrimaryKeyRelatedField(
        queryset=TenantCompetency.objects.all(),
        many=True
    )

    questions = serializers.PrimaryKeyRelatedField(
        queryset=Question.objects.all(),
        many=True
    )

    class Meta:
        model = Questionnaire
        fields = [
            'title',
            'description',
            'competencies',
            'questions'
        ]

    def validate(self, data):

        competencies = data.get("competencies", [])
        questions = data.get("questions", [])

        competency_ids = [
            competency.id
            for competency in competencies
        ]

        for question in questions:

            if question.competency.id not in competency_ids:

                raise serializers.ValidationError(
                    f"Question {question.id} does not belong to selected competencies"
                )

        return data

    def create(self, validated_data):

        competencies = validated_data.pop('competencies')
        questions = validated_data.pop('questions')

        questionnaire = Questionnaire.objects.create(
            **validated_data
        )

        questionnaire.competencies.set(competencies)
        questionnaire.questions.set(questions)

        return questionnaire
    
class ViewQNSerializer(serializers.ModelSerializer):

    qn_count = serializers.IntegerField(read_only=True)
    class Meta:
        model = Questionnaire
        fields = "__all__"
