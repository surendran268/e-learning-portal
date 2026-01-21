from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm
from .models import Profile
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from courses.models import Course, Enrollment, Progress  # ✅ Added Enrollment & Progress
from quizzes.models import Quiz

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            Profile.objects.create(user=user, role=form.cleaned_data['role'])
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            if user.profile.role == "admin":
                return redirect("admin_dashboard")
            else:
                return redirect("student_dashboard")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def admin_dashboard(request):
    if request.user.profile.role != "admin":
        return redirect("student_dashboard")

    total_courses = Course.objects.count()
    total_quizzes = Quiz.objects.count()
    total_students = User.objects.filter(profile__role="student").count()

    return render(request, "admin_panel/admin_dashboard.html", {
        "total_courses": total_courses,
        "total_quizzes": total_quizzes,
        "total_students": total_students,
    })


def home(request):
    return render(request, "home.html")


# ✅ FIXED STUDENT DASHBOARD
@login_required
def student_dashboard(request):
    user = request.user

    # Enrolled courses
    enrollments = Enrollment.objects.filter(user=user)

    # Certificates (completed progress)
    certificates = Progress.objects.filter(user=user, completed=True)

    return render(request, "student/dashboard.html", {
        "enrolled_count": enrollments.count(),       # ✔ count
        "enrollments": enrollments,                  # ✔ list
        "certificate_count": certificates.count(),   # ✔ certificates
    })


def enrolled_courses(request):
    if not request.user.is_authenticated:
        return redirect("login")

    enrolled = Enrollment.objects.filter(user=request.user)

    return render(request, "student/enrolled.html", {
        "enrolled_courses": enrolled
    })


def add_course(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        long_desc = request.POST.get('long_description')
        category = request.POST['category']
        level = request.POST['level']
        duration = request.POST['duration']
        thumbnail = request.FILES.get('thumbnail')

        Course.objects.create(
            title=title,
            description=description,
            long_description=long_desc,
            category=category,
            level=level,
            duration=duration,
            thumbnail=thumbnail,
        )

        return redirect("/admin/dashboard/")

    return render(request, "admin_panel/add_course.html")


def student_enrolled(request):
    enrolled_courses = Enrollment.objects.filter(user=request.user)

    return render(request, "student/enrolled.html", {
        "enrollments": enrolled_courses
    })
