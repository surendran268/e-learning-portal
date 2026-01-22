from django import forms
from .models import Quiz, Question


# ----------------------------
# QUIZ FORM (ADMIN)
# ----------------------------
class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['course', 'title', 'description', 'marks', 'pass_mark']

        widgets = {
            'course': forms.Select(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl bg-gray-50 focus:ring-2 focus:ring-purple-400'
            }),
            'title': forms.TextInput(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl focus:ring-2 focus:ring-purple-400',
                'placeholder': 'Enter quiz title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl focus:ring-2 focus:ring-purple-400',
                'rows': 3,
                'placeholder': 'Write a short description...'
            }),
            'marks': forms.NumberInput(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl focus:ring-2 focus:ring-purple-400',
                'placeholder': 'Total marks'
            }),
        }


# ----------------------------
# QUESTION FORM (ADMIN)
# ----------------------------
class QuestionForm(forms.ModelForm):
    CORRECT_ANSWER_CHOICES = [
        ('option1', 'Option 1'),
        ('option2', 'Option 2'),
        ('option3', 'Option 3'),
        ('option4', 'Option 4'),
    ]

    correct_answer = forms.ChoiceField(
        choices=CORRECT_ANSWER_CHOICES,
        widget=forms.Select(attrs={
            'class': 'w-full mt-2 px-4 py-3 border rounded-xl bg-gray-50 focus:ring-2 focus:ring-purple-400'
        })
    )

    class Meta:
        model = Question
        fields = [
            'quiz',
            'question_text',
            'option1',
            'option2',
            'option3',
            'option4',
            'correct_answer',
        ]

        widgets = {
            'quiz': forms.Select(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl bg-gray-50 focus:ring-2 focus:ring-purple-400'
            }),
            'question_text': forms.Textarea(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl focus:ring-2 focus:ring-purple-400',
                'rows': 3,
                'placeholder': 'Type the question here...'
            }),
            'option1': forms.TextInput(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl',
                'placeholder': 'Option 1'
            }),
            'option2': forms.TextInput(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl',
                'placeholder': 'Option 2'
            }),
            'option3': forms.TextInput(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl',
                'placeholder': 'Option 3'
            }),
            'option4': forms.TextInput(attrs={
                'class': 'w-full mt-2 px-4 py-3 border rounded-xl',
                'placeholder': 'Option 4'
            }),
        }
