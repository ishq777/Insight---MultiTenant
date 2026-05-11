# views.py
import pandas as pd
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from tenants.survey.models import Recipient, Rater



class ExcelUploadView(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request):
        file_obj = request.FILES.get('file')
        survey_id = request.data.get('survey_id')

        if not file_obj:
            return Response({"error": "No file uploaded"}, status=400)
        if not survey_id:
            return Response({"error": "survey_id required"}, status=400)

        try:
            df = pd.read_excel(file_obj)
            df.columns = df.columns.str.strip()

            grouped = df.groupby('ID')

            for emp_id, group in grouped:
                first = group.iloc[0]

                recipient = Recipient.objects.create(
                    survey_id=survey_id,
                    emp_id=emp_id,
                    name=first.get('Rater Full Name'),
                    email=first.get('Rater Email Address'),
                    rater_contact=first.get('Rater Contact'),
                    ratee_designation=first.get('Ratee Designation'),
                    ratee_department=first.get('Ratee Department'),
                )

                raters = [
                    Rater(
                        recipient=recipient,
                        name=row.get('Rater Full Name'),
                        email=row.get('Rater Email Address'),
                        contact=row.get('Rater Contact'),
                        relationship=row.get('Relationship To Ratee'),
                    )
                    for _, row in group.iterrows()
                    if row.get('Rater Email Address')
                ]

                Rater.objects.bulk_create(raters)

            return Response({"status": "success"}, status=201)

        except Exception as e:
            return Response({"error": str(e)}, status=500)