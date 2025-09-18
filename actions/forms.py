from django import forms
from .models import ClimateAction

class ClimateActionForm(forms.ModelForm):
    class Meta:
        model = ClimateAction
        fields = ['title', 'description', 'category', 'co2_saved', 'action_date']
        widgets = {
            'action_date': forms.DateInput(attrs={'type': 'date'}),
        }