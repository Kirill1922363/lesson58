from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Enrollment


@login_required
def dashboard(request):
    enrollments = (
        Enrollment.objects
        .filter(student=request.user)
        .select_related('course')
        .order_by('priority')
    )
    return render(request, 'polls/dashboard.html', {'enrollments': enrollments})
