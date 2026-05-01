from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from accounts.decorators import role_required
from accounts.models import User
from student.models import Student
from core.models import Attendance, Notice
from django.db.models import Count


def admin_login(request):
    # Custom admin login page for Admin Panel
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user and getattr(user, 'role', None) == 'admin':
            login(request, user)
            return redirect('adminpanel:dashboard')
        else:
            return render(request, 'adminpanel/login.html', {'error': 'Invalid admin credentials.'})
    return render(request, 'adminpanel/login.html')


@login_required
@role_required('admin')
def dashboard(request):
    total_students = Student.objects.count()
    total_lecturers = User.objects.filter(role='lecturer').count()
    total_attendance = Attendance.objects.count()
    present_count = Attendance.objects.filter(status='present').count()
    avg_attendance = int((present_count / total_attendance) * 100) if total_attendance > 0 else 0
    # simple defaulters count: students with <75% (calculated naively)
    defaulters = []
    for s in Student.objects.all():
        if not s.user:
            continue
        total = Attendance.objects.filter(student=s.user).count()
        present = Attendance.objects.filter(student=s.user, status='present').count()
        pct = int((present / total) * 100) if total > 0 else 0
        if pct < 75:
            defaulters.append({'name': s.name, 'roll': s.roll_number, 'percent': pct})

    recent_activity = Notice.objects.all().order_by('-posted_at')[:6]
    context = {
        'total_students': total_students,
        'total_lecturers': total_lecturers,
        'avg_attendance': avg_attendance,
        'defaulters_count': len(defaulters),
        'recent_activity': recent_activity,
    }
    return render(request, 'adminpanel/dashboard.html', context)


@login_required
@role_required('admin')
def students_view(request):
    students = Student.objects.all().order_by('roll_number')
    return render(request, 'adminpanel/students.html', {'students': students})


@login_required
@role_required('admin')
def lecturers_view(request):
    lecturers = User.objects.filter(role='lecturer').order_by('name')
    return render(request, 'adminpanel/lecturers.html', {'lecturers': lecturers})


@login_required
@role_required('admin')
def classes_view(request):
    # No Class model exists yet — provide sample data for UI
    classes = [
        {'id':1,'name':'DB - Section A','students':62,'lecturer':'Dr. Smith'},
        {'id':2,'name':'OS - Section B','students':58,'lecturer':'Prof. Jane'},
    ]
    return render(request, 'adminpanel/classes.html', {'classes': classes})


@login_required
@role_required('admin')
def attendance_view(request):
    records = Attendance.objects.select_related().order_by('-date')[:200]
    return render(request, 'adminpanel/attendance.html', {'records': records})


@login_required
@role_required('admin')
def reports_view(request):
    return render(request, 'adminpanel/reports.html')


@login_required
@role_required('admin')
def defaulters_view(request):
    defaulters = []
    for s in Student.objects.all():
        if not s.user:
            continue
        total = Attendance.objects.filter(student=s.user).count()
        present = Attendance.objects.filter(student=s.user, status='present').count()
        pct = int((present / total) * 100) if total > 0 else 0
        if pct < 75:
            defaulters.append({'name': s.name, 'roll': s.roll_number, 'percent': pct})
    return render(request, 'adminpanel/defaulters.html', {'defaulters': defaulters})


@login_required
@role_required('admin')
def notifications_view(request):
    notices = Notice.objects.all().order_by('-posted_at')[:50]
    return render(request, 'adminpanel/notifications.html', {'notices': notices})


@login_required
@role_required('admin')
def settings_view(request):
    # basic profile settings UI
    return render(request, 'adminpanel/settings.html')

