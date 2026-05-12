from django.urls import path
from .views import QuestionCreateView,QuestionView,QuestionModifyView

urlpatterns = [

    # view all questions of competency
    path("competencies/<uuid:pk>/qns/view",QuestionView.as_view(),name="question-list"),

    # create question for competency
    path("competencies/<uuid:pk>/qns/create/",QuestionCreateView.as_view(),name="question-create"),

    # modify specific question of competency
    path("competencies/<uuid:pk>/qns/modify/<uuid:question_id>/", QuestionModifyView.as_view(), name="question-modify"),
]