from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.student_dashboard, name="student_dashboard"),

    path("enrolled/", views.enrolled_courses, name="enrolled_courses"),

    path("my-courses/", views.my_courses, name="my_courses"),

    path("certificates/", views.my_certificates, name="my_certificates"),

    path("learning/", views.my_learning, name="my_learning"),
]
