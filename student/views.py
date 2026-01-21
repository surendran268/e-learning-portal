from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from courses.models import Enrollment, Progress
from quizzes.models import Quiz

@login_required
def student_dashboard(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    enrolled_count = enrollments.count()

    quiz_taken = Quiz.objects.filter(attempts__user=request.user).count() if hasattr(Quiz, "attempts") else 0
    certificates = Progress.objects.filter(user=request.user, completed=True).count()

    courses = [en.course for en in enrollments]

    return render(request, "student/dashboard.html", {
        "enrolled_count": enrolled_count,
        "quiz_taken": quiz_taken,
        "certificates": certificates,
        "courses": courses
    })


@login_required
def enrolled_courses(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "student/enrolled.html", {
        "enrollments": enrollments
    })


@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "student/my_courses.html", {
        "courses": [e.course for e in enrollments]
    })


@login_required
def my_certificates(request):
    completed = Progress.objects.filter(user=request.user, completed=True)
    return render(request, "student/certificates.html", {
        "completed_courses": completed
    })


@login_required
def my_learning(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "student/learning.html", {
        "courses": [e.course for e in enrollments]
    })
