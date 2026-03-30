# reports/forms.py
from django import forms

from .models import Report

class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['issue_type', 'description', 'name', 'email']  # Add 'name' and 'email'

    name = forms.CharField(max_length=100, required=True, label="Your Name")
    email = forms.EmailField(required=True, label="Your Email")