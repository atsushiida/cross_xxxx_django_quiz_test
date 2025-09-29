from django import forms
from .models import Quiz


class CreateQuizForm(forms.ModelForm):
    
    class Meta:
        model = Quiz
        fields = ['title', 'question','answer',]