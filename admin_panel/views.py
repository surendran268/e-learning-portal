from django.shortcuts import render, redirect, get_object_or_404
from courses.models import Course, CourseMaterial
from django.contrib.auth.models import User
from quizzes.models import Quiz
from courses.models import Course, Lesson  

# ---------------------------
# ADMIN DASHBOARD VIEW
# ---------------------------
def admin_dashboard(request):
    total_courses = Course.objects.count()
    total_students = User.objects.count()
    total_materials = CourseMaterial.objects.count()
    total_quizzes = Quiz.objects.count()

    return render(request, "admin_panel/admin_dashboard.html", {
        "total_courses": total_courses,
        "total_students": total_students,
        "total_quizzes": total_quizzes,
        "total_materials": total_materials,
    })


# ---------------------------
# ADD COURSE VIEW
# ---------------------------
def add_course(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        thumbnail = request.FILES.get("thumbnail")

        Course.objects.create(
            title=title,
            description=description,
            thumbnail=thumbnail
        )

        return redirect("manage_courses")

    return render(request, "admin_panel/add_course.html")

def add_lesson(request):
    courses = Course.objects.all()
    if request.method == "POST":
        Lesson.objects.create(
            course = Course.objects.get(id=request.POST["course"]),
            title = request.POST["title"],
            content = request.POST["content"],
            video_url = request.POST.get("video_url"),
            order = request.POST["order"]
        )
        return redirect("admin_dashboard")

    return render(request, "admin_panel/add_lesson.html", {"courses": courses})



# ---------------------------
# ADD MATERIAL VIEW
# ---------------------------
def add_material(request):
    courses = Course.objects.all()

    if request.method == "POST":
        course = Course.objects.get(id=request.POST.get("course"))
        title = request.POST.get("title")
        file = request.FILES.get("file")

        CourseMaterial.objects.create(
            course=course,
            title=title,
            file=file
        )

        return redirect("admin_dashboard")

    return render(request, "admin_panel/add_material.html", {"courses": courses})


# ---------------------------
# ADD QUIZ VIEW
# ---------------------------
def add_quiz(request):
    if request.method == "POST":
        course_id = request.POST.get("course")
        title = request.POST.get("title")
        description = request.POST.get("description")
        marks = request.POST.get("marks") or 0

        course = Course.objects.get(id=course_id)

        Quiz.objects.create(
            course=course,
            title=title,
            description=description,
            marks=marks
        )

        return redirect("admin_dashboard")

    courses = Course.objects.all()
    return render(request, "admin_panel/add_quiz.html", {"courses": courses})

from quizzes.models import Quiz, Question
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404


@login_required
def add_question(request):
    quizzes = Quiz.objects.all()

    if request.method == "POST":
        quiz_id = request.POST.get("quiz")
        quiz = get_object_or_404(Quiz, id=quiz_id)

        Question.objects.create(
            quiz=quiz,
            question_text=request.POST.get("question_text"),
            option1=request.POST.get("option1"),
            option2=request.POST.get("option2"),
            option3=request.POST.get("option3"),
            option4=request.POST.get("option4"),
            correct_answer=request.POST.get("correct_answer"),
        )

        return redirect("manage_quizzes")

    return render(request, "admin_panel/add_question.html", {
        "quizzes": quizzes
    })


# ---------------------------
# MANAGE COURSES (LIST ALL COURSES)
# ---------------------------
from courses.models import Course

def manage_courses(request):
    courses = Course.objects.all()
    return render(request, "admin_panel/manage_courses.html", {
        "courses": courses
    })


# ---------------------------
# DELETE COURSE VIEW  ✅ (NEW)
# ---------------------------
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect("manage_courses")
