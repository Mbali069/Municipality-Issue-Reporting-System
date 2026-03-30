from django.shortcuts import render
from reports.models import Report


from django.shortcuts import render
from reports.models import Report

def track(request):
    report = None
    if request.method == 'POST':
        reference_number = request.POST.get('reference_number')
        try:
            report = Report.objects.get(reference_number=reference_number)
        except Report.DoesNotExist:
            report = None
            messages.error(request, 'No report found with that reference number.')

    return render(request, 'track.html', {'report': report})