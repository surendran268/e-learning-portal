from django.urls import path
from . import views  # <-- IMPORTANT: import views so delete_course works

urlpatterns = [
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("add-course/", views.add_course, name="add_course"),
    path("add-lesson/", views.add_lesson, name="add_lesson"),
    path("manage-courses/", views.manage_courses, name="manage_courses"),
    path("delete-course/<int:course_id>/", views.delete_course, name="delete_course"),
    path("add-material/", views.add_material, name="add_material"),
     path("add-question/", views.add_question, name="add_question"),
    path("add-quiz/", views.add_quiz, name="add_quiz"),
]
