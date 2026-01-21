from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts.views import (
    home,
    login_view,
    register_view,
    logout_view,
    admin_dashboard,
    student_dashboard
)

urlpatterns = [
    path("", home, name="home"),

    # Django Admin
    path("admin/", admin.site.urls),

    # Authentication
    path("login/", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("logout/", logout_view, name="logout"),

    # Dashboards
    path("admin/dashboard/", admin_dashboard, name="admin_dashboard"),
    path("student/dashboard/", student_dashboard, name="student_dashboard"),

    # Courses App
    path("courses/", include("courses.urls")),

    # Quizzes App
    path("quizzes/", include("quizzes.urls")),

    # AI Tutor Chatbot
    path("chatbot/", include("chatbot.urls")),

    # Admin Panel
    path("admin-panel/", include("admin_panel.urls")),
    path("admin-panel/courses/", include("courses.admin_urls")),


    # Student Actions (ONLY once)
    path("student/", include("student.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
