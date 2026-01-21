from django.urls import path
from . import admin_views

urlpatterns = [
    path("lessons/", admin_views.manage_lessons, name="manage_lessons"),
    path("lessons/add/", admin_views.add_lesson, name="add_lesson"),
    path("lessons/<int:lesson_id>/edit/", admin_views.edit_lesson, name="edit_lesson"),
    path("lessons/<int:lesson_id>/delete/", admin_views.delete_lesson, name="delete_lesson"),
]
