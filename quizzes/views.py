from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_protect

from .models import Quiz, Question, QuizResult
from courses.models import Course, Enrollment, Lesson
from .ai_recommender import recommend_difficulty


# -------------------------------------------------
# CHECK ACCESS → REDIRECT TO TAKE QUIZ
# -------------------------------------------------
@login_required
def quiz_page(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    course = quiz.course

    # Must be enrolled
    if not Enrollment.objects.filter(user=request.user, course=course).exists():
        return render(request, "quizzes/locked.html", {
            "message": "You must enroll in this course to access the quiz."
        })

    # Must complete all lessons
    lessons = Lesson.objects.filter(course=course)
    total = lessons.count()
    completed = lessons.filter(completed_by=request.user).count()

    if total > 0 and completed < total:
        return render(request, "quizzes/locked.html", {
            "message": "Please complete all lessons to unlock the quiz."
        })

    return redirect("take_quiz", quiz_id=quiz.id)


# -------------------------------------------------
# TAKE QUIZ PAGE
# -------------------------------------------------
@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)

    if not Enrollment.objects.filter(user=request.user, course=quiz.course).exists():
        return render(request, "quizzes/locked.html", {
            "message": "You must enroll in this course to attempt the quiz."
        })

    questions = quiz.questions.all()

    if questions.count() == 0:
        return render(request, "quizzes/locked.html", {
            "message": "No questions added for this quiz yet."
        })

    return render(request, "quizzes/take_quiz.html", {
        "quiz": quiz,
        "questions": questions
    })


# -------------------------------------------------
# SUBMIT QUIZ & EVALUATE (FIXED)
# -------------------------------------------------
@csrf_protect
@login_required
def quiz_submit(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    course = quiz.course
    questions = quiz.questions.all()

    correct_count = 0
    total = questions.count()

    for q in questions:
        selected = request.POST.get(f"question_{q.id}")

        if not selected:
            continue

        # 🔥 FIX: normalize both values
        if selected.strip().lower() == q.correct_answer.strip().lower():
            correct_count += 1

    percentage = int((correct_count / total) * 100) if total > 0 else 0

    # 🔥 FIX: safe pass_mark
    pass_mark = quiz.pass_mark if quiz.pass_mark is not None else 0
    passed = percentage >= pass_mark

    QuizResult.objects.update_or_create(
        user=request.user,
        quiz=quiz,
        defaults={
            "course": course,
            "score": percentage,
            "passed": passed
        }
    )

    return render(request, "quizzes/quiz_result.html", {
        "quiz": quiz,
        "course": course,
        "score": percentage,
        "passed": passed,
    })


# -------------------------------------------------
# ADMIN – ADD QUIZ
# -------------------------------------------------
@login_required
def add_quiz(request):
    courses = Course.objects.all()

    if request.method == "POST":
        Quiz.objects.create(
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            marks=request.POST.get("marks") or 0,
            pass_mark=request.POST.get("pass_mark") or 0,
            course=get_object_or_404(Course, id=request.POST.get("course"))
        )
        return redirect("admin_dashboard")

    return render(request, "admin_panel/add_quiz.html", {
        "courses": courses
    })


# -------------------------------------------------
# ADMIN – MANAGE QUIZZES
# -------------------------------------------------
@login_required
def manage_quizzes(request):
    quizzes = Quiz.objects.all()
    return render(request, "admin_panel/manage_quizzes.html", {
        "quizzes": quizzes
    })


# -------------------------------------------------
# ADMIN – ADD QUESTION
# -------------------------------------------------
@login_required
def add_question(request):
    quizzes = Quiz.objects.all()

    if request.method == "POST":
        quiz = get_object_or_404(Quiz, id=request.POST.get("quiz"))

        Question.objects.create(
            quiz=quiz,
            question_text=request.POST.get("question_text"),
            option1=request.POST.get("option1"),
            option2=request.POST.get("option2"),
            option3=request.POST.get("option3"),
            option4=request.POST.get("option4"),
            correct_answer=request.POST.get("correct_answer")
        )

        return redirect("manage_quizzes")

    return render(request, "admin_panel/add_question.html", {
        "quizzes": quizzes
    })
