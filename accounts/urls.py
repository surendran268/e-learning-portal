from django.urls import path
from .views import (
    home,
    login_view,
    register_view,
    logout_view,
    admin_dashboard,
    student_dashboard,
    student_enrolled
)

urlpatterns = [
    path('', home, name="home"),
    path('login/', login_view, name="login"),
    path('register/', register_view, name="register"),
    path('logout/', logout_view, name="logout"),

    path('admin/dashboard/', admin_dashboard, name="admin_dashboard"),
    path('student/dashboard/', student_dashboard, name="student_dashboard"),
    path("enrolled/", student_enrolled, name="student_enrolled"),

]
