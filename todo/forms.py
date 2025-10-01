from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'description', 'category']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', "placeholder":"Task Name"}),
            "description": forms.TextInput(attrs={'class': 'form-control', "placeholder":"Task Description"}),
            # "category": forms.Select(attrs={'class': 'form-control', "placeholder":"Task Category"})

        }