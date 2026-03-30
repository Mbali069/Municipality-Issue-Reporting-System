# reports/models.py
from django.db import models
import random
import string


class Report(models.Model):
    ISSUE_CHOICES = [
        ('water', 'Water'),
        ('electricity', 'Electricity'),
        ('pothole', 'Pothole'),
    ]
    
    # Issue type and description
    issue_type = models.CharField(max_length=20, choices=ISSUE_CHOICES)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Reported')
    
    # Generating unique reference number
    reference_number = models.CharField(max_length=10, unique=True, blank=True)
    
    # Name and email of the person reporting the issue
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(max_length=254, blank=True, null=True)

    def __str__(self):
        return f"{self.issue_type} - {self.status} - {self.reference_number}"

    # Automatically generate a reference number when saving the report
    def save(self, *args, **kwargs):
        if not self.reference_number:
            self.reference_number = self.generate_reference_number()
        super().save(*args, **kwargs)

    # Function to generate a random reference number
    def generate_reference_number(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))