from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Lesson
from django.contrib import messages

# ---------------------------
# LIST ALL LESSONS
# ---------------------------
def manage_lessons(request):
    courses = Course.objects.all()
    lessons = Lesson.objects.order_by("course", "order")

    return render(request, "admin_panel/manage_lessons.html", {
        "courses": courses,
        "lessons": lessons
    })


# ---------------------------
# ADD LESSON
# ---------------------------
def add_lesson(request):
    courses = Course.objects.all()

    if request.method == "POST":
        course_id = request.POST.get("course")
        title = request.POST.get("title")
        content = request.POST.get("content")
        video_url = request.POST.get("video_url")
        order = request.POST.get("order") or 1

        course = get_object_or_404(Course, id=course_id)

        Lesson.objects.create(
            course=course,
            title=title,
            content=content,
            video_url=video_url,
            order=order
        )

        messages.success(request, "Lesson added successfully!")
        return redirect("manage_lessons")

    return render(request, "admin_panel/add_lesson.html", {"courses": courses})


# ---------------------------
# EDIT LESSON
# ---------------------------
def edit_lesson(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    courses = Course.objects.all()

    if request.method == "POST":
        lesson.course_id = request.POST.get("course")
        lesson.title = request.POST.get("title")
        lesson.content = request.POST.get("content")
        lesson.video_url = request.POST.get("video_url")
        lesson.order = request.POST.get("order") or lesson.order

        lesson.save()

        messages.success(request, "Lesson updated successfully!")
        return redirect("manage_lessons")

    return render(request, "admin_panel/edit_lesson.html", {
        "lesson": lesson,
        "courses": courses
    })


# ---------------------------
# DELETE LESSON
# ---------------------------
def delete_lesson(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    lesson.delete()

    messages.success(request, "Lesson deleted successfully!")
    return redirect("manage_lessons")
