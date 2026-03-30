# reports/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ReportForm
from .models import Report
from django.core.mail import send_mail

from django.core.mail import send_mail
from django.conf import settings

def report_issue(request):
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = Report.objects.create(
                issue_type=form.cleaned_data['issue_type'],
                description=form.cleaned_data['description'],
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
            )

            # ✅ Send email to the person who filled the form
            send_mail(
                'Issue Reported Successfully',
                f'''
Hello {report.name},

Your issue has been reported successfully.

Reference Number: {report.reference_number}
Issue Type: {report.issue_type}
Status: {report.status}

Thank you.
                ''',
                settings.EMAIL_HOST_USER,   # sender
                [report.email],             # recipient
                fail_silently=True,         # prevents crash
            )

            messages.success(
                request,
                f'Your issue has been reported! Reference number: {report.reference_number}'
            )

            return redirect('track')

    else:
        form = ReportForm()

    return render(request, 'report.html', {'form': form})