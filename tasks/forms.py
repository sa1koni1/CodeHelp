from django import forms
from .models import Task, Answer


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'code']


class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ['text', 'code']

    def clean(self):
        cleaned = super().clean()
        if not cleaned.get('text') and not cleaned.get('code'):
            raise forms.ValidationError('Напишите объяснение или добавьте код.')
        return cleaned