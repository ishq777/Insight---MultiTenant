from django.urls import path
from .views import QuestionCreateView,QuestionView,QuestionModifyView

urlpatterns = [

    # view all questions of competency
    path("competencies/<int:pk>/qns/view",QuestionView.as_view(),name="question-list"),

    # create question for competency
    path("competencies/<int:pk>/qns/create/",QuestionCreateView.as_view(),name="question-create"),

    # modify specific question of competency
    path("competencies/<int:pk>/qns/modify/<int:question_id>/", QuestionModifyView.as_view(), name="question-modify"),
]