from django import forms
from .models import WasteScan


class WasteScanForm(forms.ModelForm):
    class Meta:
        model = WasteScan
        fields = ['image']
