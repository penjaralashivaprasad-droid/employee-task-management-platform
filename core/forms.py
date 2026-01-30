from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Project, Task


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        # IMPORTANT: include password fields explicitly
        fields = [
            'username',
            'email',
            'role',
            'department',
            'password1',
            'password2',
        ]


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'name',
            'description',
            'start_date',
            'end_date',
        ]


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            'title',
            'description',
            'project',
            'assigned_to',
            'priority',
            'status',
            'deadline',
        ]
