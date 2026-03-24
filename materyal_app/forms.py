from django import forms
from .models import DersMateryali

class MateryalForm(forms.ModelForm):
    class Meta:
        model = DersMateryali
        fields = ['baslik', 'aciklama', 'kapak_resmi', 'dosya']
        widgets = {
            'baslik': forms.TextInput(attrs={'class': 'form-control'}),
            'aciklama': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'kapak_resmi': forms.FileInput(attrs={'class': 'form-control'}),
            'dosya': forms.FileInput(attrs={'class': 'form-control'}),
        }
