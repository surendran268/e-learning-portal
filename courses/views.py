from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .models import Course, CourseMaterial, Enrollment, Progress, Lesson
from quizzes.models import Quiz, QuizResult
from .forms import CourseForm, MaterialForm


# ------------------ ADMIN ------------------ #

def add_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("manage_courses")
    else:
        form = CourseForm()
    return render(request, "admin_panel/add_course.html", {"form": form})


def manage_courses(request):
    courses = Course.objects.all()
    return render(request, "admin_panel/manage_courses.html", {"courses": courses})


def add_material(request):
    courses = Course.objects.all()

    if request.method == "POST":
        course = get_object_or_404(Course, id=request.POST["course"])
        title = request.POST["title"]
        file = request.FILES["file"]

        CourseMaterial.objects.create(course=course, title=title, file=file)
        return redirect("admin_dashboard")

    return render(request, "admin_panel/add_material.html", {"courses": courses})


# ------------------ STUDENT ------------------ #

def course_list(request):
    courses = Course.objects.all()
    return render(request, "courses/course_list.html", {"courses": courses})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    is_enrolled = False

    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(
            user=request.user, course=course
        ).exists()

    return render(request, "courses/course_detail.html", {
        "course": course,
        "is_enrolled": is_enrolled,
    })


@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    Enrollment.objects.get_or_create(user=request.user, course=course)
    Progress.objects.get_or_create(user=request.user, course=course)

    return redirect("start_course", course_id=course.id)


@login_required
def start_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    progress, _ = Progress.objects.get_or_create(
        user=request.user, course=course
    )

    lessons = Lesson.objects.filter(course=course).order_by("order")

    # mark lesson completion state
    for lesson in lessons:
        lesson.is_completed = lesson.completed_by.filter(
            id=request.user.id
        ).exists()

    lessons_total = lessons.count()
    lessons_completed = lessons.filter(
        completed_by=request.user
    ).count()

    # 🔑 IMPORTANT FIX — fetch quiz safely
    quiz = Quiz.objects.filter(course=course).first()

    quiz_passed = QuizResult.objects.filter(
        user=request.user,
        course=course,
        passed=True
    ).exists()

    return render(request, "courses/start_course.html", {
        "course": course,
        "progress": progress.progress,
        "completed": progress.completed,
        "lessons": lessons,
        "lessons_total": lessons_total,
        "lessons_completed": lessons_completed,
        "quiz": quiz,                     # 👈 FIX
        "quiz_passed": quiz_passed,
    })


@login_required
def view_lesson(request, course_id, lesson_id):
    course = get_object_or_404(Course, id=course_id)
    lessons = list(
        Lesson.objects.filter(course=course).order_by("order")
    )
    lesson = get_object_or_404(Lesson, id=lesson_id, course=course)

    # mark completed
    lesson.completed_by.add(request.user)

    completed_count = Lesson.objects.filter(
        course=course, completed_by=request.user
    ).count()
    total_count = len(lessons)

    progress = Progress.objects.get(user=request.user, course=course)
    progress.progress = int((completed_count / total_count) * 100)
    if progress.progress >= 100:
        progress.completed = True
    progress.save()

    index = lessons.index(lesson)
    previous_lesson = lessons[index - 1] if index > 0 else None
    next_lesson = lessons[index + 1] if index < total_count - 1 else None

    return render(request, "courses/lesson_detail.html", {
        "course": course,
        "lesson": lesson,
        "previous_lesson": previous_lesson,
        "next_lesson": next_lesson,
    })


@login_required
def complete_lesson(request, course_id, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id, course_id=course_id)
    lesson.completed_by.add(request.user)
    return redirect("start_course", course_id=course_id)

@login_required
def update_progress(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == "POST":
        progress_val = int(request.POST.get("progress", 0))

        progress_obj, _ = Progress.objects.get_or_create(
            user=request.user,
            course=course
        )

        progress_obj.progress = progress_val
        progress_obj.completed = progress_val >= 100
        progress_obj.save()

    return redirect(f"/courses/{course_id}/start/")



# ------------------ CERTIFICATE ------------------ #

@login_required
def certificate(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    quiz_result = QuizResult.objects.filter(
        user=request.user, course=course, passed=True
    ).exists()

    if not quiz_result:
        return HttpResponse(
            "You must pass the quiz to download the certificate.",
            status=403
        )

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'attachment; filename="{course.title}_certificate.pdf"'
    )

    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 26)
    p.drawString(150, 750, "Certificate of Completion")

    p.setFont("Helvetica", 18)
    p.drawString(100, 700, "This certificate is awarded to:")
    p.setFont("Helvetica-Bold", 20)
    p.drawString(100, 660, request.user.username)

    p.setFont("Helvetica", 16)
    p.drawString(100, 620, "For successfully completing the course:")
    p.setFont("Helvetica-Bold", 18)
    p.drawString(100, 590, course.title)

    p.setFont("Helvetica", 14)
    p.drawString(100, 540, "Congratulations and keep learning!")

    p.showPage()
    p.save()
    return response
