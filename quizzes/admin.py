from django.contrib import admin
from .models import Quiz, Question, QuizResult


# -------------------------
# QUESTION ADMIN
# -------------------------
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_text", "quiz", "correct_answer")
    search_fields = ("question_text",)
    list_filter = ("quiz",)


# -------------------------
# QUIZ ADMIN
# -------------------------
@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "marks")
    search_fields = ("title",)
    list_filter = ("course", "marks")


# -------------------------
# QUIZ RESULT ADMIN
# -------------------------
@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    list_display = ("user", "quiz", "score", "passed", "taken_on")
    search_fields = ("user__username", "quiz__title")
    list_filter = ("passed", "score", "taken_on")
