from django.urls import path
from . import views

urlpatterns = [
    # Admin
    path("admin/add-quiz/", views.add_quiz, name="add_quiz"),
    path("admin/manage-quizzes/", views.manage_quizzes, name="manage_quizzes"),
    path("admin/add-question/", views.add_question, name="add_question"),

    # Student — Take Quiz
    path("take/<int:quiz_id>/", views.take_quiz, name="take_quiz"),

    # Student — Submit Quiz (FIXED)
    path("submit/<int:quiz_id>/", views.quiz_submit, name="quiz_submit"),

    # Quiz result page
    path("result/<int:quiz_id>/", views.quiz_submit, name="quiz_result"),
]
