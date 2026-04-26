from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from core.models import Attendance, Marks, Note
from django.db.models import Count, Avg


@login_required
@role_required('principal')
def dashboard(request):
    # Minimal analytics for principal
    total_students = 0
    attendance_distribution = []
    marks_summary = []
    # Provide endpoints to fetch actual data via core APIs
    return render(request, 'principal/dashboard.html', {
        'total_students': total_students,
        'attendance_distribution': attendance_distribution,
        'marks_summary': marks_summary,
    })
