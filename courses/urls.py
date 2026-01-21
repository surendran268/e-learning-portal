from django.urls import path
from . import views

urlpatterns = [
    # Course List
    path("", views.course_list, name="course_list"),
    path("list/", views.course_list, name="course_list_list"),

    # Course Detail
    path("<int:course_id>/", views.course_detail, name="course_detail"),

    # Enrollment
    path("<int:course_id>/enroll/", views.enroll_course, name="enroll_course"),

    # Course Learning Page
    path("<int:course_id>/start/", views.start_course, name="start_course"),

    # Lessons
    path("<int:course_id>/lesson/<int:lesson_id>/", views.view_lesson, name="view_lesson"),
    path("<int:course_id>/lesson/<int:lesson_id>/complete/", views.complete_lesson, name="complete_lesson"),

    # Progress update
    path("<int:course_id>/progress/", views.update_progress, name="update_progress"),

    # Certificate
    path("<int:course_id>/certificate/", views.certificate, name="certificate"),
]
