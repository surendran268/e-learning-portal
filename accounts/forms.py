from django import forms
from django.contrib.auth.models import User
from .models import Profile

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
    role = forms.ChoiceField(
        choices=[("student", "Student"), ("admin", "Admin")],
        label="Register as"
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email

    def save(self, commit=True):
        # Create the user safely (hashed password)
        user = super().save(commit=False)
        raw_password = self.cleaned_data["password"]
        user.set_password(raw_password)

        if commit:
            user.save()

            # Create Profile with role
            Profile.objects.create(
                user=user,
                role=self.cleaned_data["role"]
            )

        return user
