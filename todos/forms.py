from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    """Form untuk membuat/edit todo"""

    class Meta:
        model = Todo
        fields = ['title', 'description', 'is_completed']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'input',
                'placeholder': 'Apa yang perlu diselesaikan?',
                'autocomplete': 'off',
                'data-composer-input': 'true',
            }),
            'description': forms.Textarea(attrs={
                'class': 'textarea',
                'placeholder': 'Tulis konteks atau langkah berikutnya…',
                'rows': 5,
            }),
            'is_completed': forms.CheckboxInput(attrs={
                'class': 'checkbox-input',
            }),
        }
        labels = {
            'title': 'Judul tugas',
            'description': 'Catatan',
            'is_completed': 'Tandai sebagai selesai',
        }
