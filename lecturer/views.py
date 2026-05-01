from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from accounts.decorators import role_required
from core.models import Attendance, Note, Marks
from student.models import Student
from django.db.models import Count, Q


@login_required
@role_required('lecturer')
def dashboard(request):
    # Simple lecturer dashboard with forms to upload notes and enter marks
    notes = Note.objects.all().order_by('-uploaded_at')[:10]
    if request.method == 'POST' and request.FILES.get('file'):
        sub = request.POST.get('subject', 'General')
        f = request.FILES['file']
        Note.objects.create(subject=sub, file=f, uploaded_by=request.user)
        return redirect('lecturer:dashboard')
    return render(request, 'lecturer/dashboard.html', {'notes': notes})


@login_required
@role_required('lecturer')
def take_attendance(request):
    students = Student.objects.all().order_by('roll_number')
    if request.method == 'POST':
        subject = request.POST.get('subject', 'General')
        date_str = request.POST.get('date')
        try:
            date = timezone.datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else timezone.now().date()
        except Exception:
            date = timezone.now().date()

        present_ids = request.POST.getlist('present')
        for s in students:
            if not s.user:
                continue
            status = 'present' if str(s.id) in present_ids else 'absent'
            Attendance.objects.create(student=s.user, subject=subject, date=date, status=status)

        messages.success(request, 'Attendance submitted successfully')
        return redirect('lecturer:attendance')

    return render(request, 'lecturer/take_attendance.html', {'students': students})


@login_required
@role_required('lecturer')
def students_view(request):
    students = Student.objects.all().order_by('roll_number')
    student_stats = []
    for s in students:
        if not s.user:
            percent = 0
        else:
            total = Attendance.objects.filter(student=s.user).count()
            present = Attendance.objects.filter(student=s.user, status='present').count()
            percent = int((present / total) * 100) if total > 0 else 0
        student_stats.append({'id': s.id, 'name': s.name, 'roll': s.roll_number, 'percent': percent})
    return render(request, 'lecturer/students.html', {'students': student_stats})


@login_required
@role_required('lecturer')
def defaulters_view(request):
    students = Student.objects.all().order_by('roll_number')
    defaulters = []
    for s in students:
        if not s.user:
            percent = 0
        else:
            total = Attendance.objects.filter(student=s.user).count()
            present = Attendance.objects.filter(student=s.user, status='present').count()
            percent = int((present / total) * 100) if total > 0 else 0
        if percent < 75:
            defaulters.append({'id': s.id, 'name': s.name, 'roll': s.roll_number, 'percent': percent})
    return render(request, 'lecturer/defaulters.html', {'defaulters': defaulters})
