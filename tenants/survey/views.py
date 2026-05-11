# views.py

import pandas as pd

from collections import defaultdict

from django.db import transaction

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated

from .models import (
    Survey,
    Recipient,
    Rater,
    SurveyQN
)

from .serializers import (
    SurveySerializer,
    RecipientSerializer,
    RaterSerializer,
    SurveyQNSerializer
)


# =====================================================
# SURVEY CRUD
# =====================================================

class SurveyViewSet(ModelViewSet):

    queryset = Survey.objects.all()

    serializer_class = SurveySerializer

    permission_classes = [IsAuthenticated]


# =====================================================
# EXCEL UPLOAD
# =====================================================

class RecipientExcelUploadView(APIView):

    permission_classes = [IsAuthenticated]

    parser_classes = [MultiPartParser]

    REQUIRED_COLUMNS = [
        "Employee ID",
        "Ratee Full Name",
        "Ratee Email Address",
        "Ratee Contact",
        "Ratee Designation",
        "Ratee Department",
        "Rater Full Name",
        "Rater Email Address",
        "Rater Contact",
        "Relationship To Ratee",
    ]

    @transaction.atomic
    def post(self, request):

        survey_id = request.data.get("survey_id")

        file_obj = request.FILES.get("file")

        if not survey_id:
            return Response(
                {"error": "survey_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not file_obj:
            return Response(
                {"error": "Excel file is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            survey = Survey.objects.get(id=survey_id)

        except Survey.DoesNotExist:
            return Response(
                {"error": "Survey not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            df = pd.read_excel(file_obj)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        missing_columns = [
            column
            for column in self.REQUIRED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            return Response(
                {
                    "error": "Missing columns",
                    "missing_columns": missing_columns
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        Recipient.objects.filter(
            survey=survey
        ).delete()

        grouped_rows = defaultdict(list)

        for _, row in df.iterrows():

            emp_id = str(
                row.get("Employee ID")
            ).strip()

            if not emp_id or emp_id == "nan":
                continue

            grouped_rows[emp_id].append(row)

        recipients_created = []

        for emp_id, rows in grouped_rows.items():

            first = rows[0]

            recipient_data = {
                "survey": survey.id,
                "emp_id": emp_id,
                "name": str(
                    first.get("Ratee Full Name", "")
                ).strip(),
                "email": str(
                    first.get("Ratee Email Address", "")
                ).strip(),
                "rater_contact": str(
                    first.get("Ratee Contact", "")
                ).strip(),
                "ratee_designation": str(
                    first.get("Ratee Designation", "")
                ).strip(),
                "ratee_department": str(
                    first.get("Ratee Department", "")
                ).strip(),
            }

            recipient_serializer = RecipientSerializer(
                data=recipient_data
            )

            recipient_serializer.is_valid(
                raise_exception=True
            )

            recipient = recipient_serializer.save()

            seen_raters = set()

            for row in rows:

                rater_email = str(
                    row.get("Rater Email Address", "")
                ).strip().lower()

                if not rater_email:
                    continue

                if rater_email in seen_raters:
                    continue

                seen_raters.add(rater_email)

                rater_data = {
                    "recipient": recipient.id,
                    "name": str(
                        row.get("Rater Full Name", "")
                    ).strip(),
                    "email": rater_email,
                    "contact": str(
                        row.get("Rater Contact", "")
                    ).strip(),
                    "relationship": str(
                        row.get("Relationship To Ratee", "")
                    ).strip(),
                }

                rater_serializer = RaterSerializer(
                    data=rater_data
                )

                rater_serializer.is_valid(
                    raise_exception=True
                )

                rater_serializer.save()

            recipients_created.append(recipient)

        return Response(
            {
                "message": "Upload successful",
                "recipients_count": len(recipients_created)
            },
            status=status.HTTP_201_CREATED
        )


# =====================================================
# ATTACH QUESTIONNAIRE
# =====================================================

class AttachQuestionnaireView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = SurveyQNSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


# =====================================================
# FINALIZE SURVEY
# =====================================================

class FinalizeSurveyView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        survey_id = request.data.get("survey_id")

        if not survey_id:
            return Response(
                {"error": "survey_id required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            survey = Survey.objects.get(id=survey_id)

        except Survey.DoesNotExist:
            return Response(
                {"error": "Survey not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if not survey.recipients.exists():
            return Response(
                {"error": "Recipients missing"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not survey.survey_questionnaires.exists():
            return Response(
                {"error": "Questionnaire missing"},
                status=status.HTTP_400_BAD_REQUEST
            )

        survey.is_draft = False

        survey.save()

        return Response(
            {"message": "Survey finalized"},
            status=status.HTTP_200_OK
        )