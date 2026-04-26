from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from core.models import Attendance, Marks, Note, Notice, CalendarEvent
from django.db.models import Avg, Count, Q


@login_required
@role_required('student')
def dashboard(request):
    user = request.user

    total = Attendance.objects.filter(student=user).count()
    present = Attendance.objects.filter(student=user, status='present').count()
    attendance_pct = round((present / total) * 100, 2) if total else 0

    attendance_by_subject_qs = Attendance.objects.filter(student=user).values('subject').annotate(total=Count('id'), present=Count('id', filter=Q(status='present')))
    attendance_by_subject = []
    for a in attendance_by_subject_qs:
        pct = round((a['present'] / a['total']) * 100, 2) if a['total'] else 0
        attendance_by_subject.append({'subject': a['subject'], 'total': a['total'], 'present': a['present'], 'pct': pct})

    marks_qs = list(Marks.objects.filter(student=user))
    marks_avg = round(sum([m.total for m in marks_qs]) / len(marks_qs), 2) if marks_qs else 0
    avg_internal = round(sum([m.internal for m in marks_qs]) / len(marks_qs), 2) if marks_qs else 0
    avg_external = round(sum([m.external for m in marks_qs]) / len(marks_qs), 2) if marks_qs else 0

    notes = Note.objects.all().order_by('-uploaded_at')[:5]
    notices = Notice.objects.all().order_by('-posted_at')[:5]
    events = CalendarEvent.objects.all().order_by('date')[:5]
    subjects_count = max(len(attendance_by_subject), len(marks_qs))

    context = {
        'attendance_pct': attendance_pct,
        'attendance_by_subject': attendance_by_subject,
        'marks': marks_qs,
        'avg_internal': avg_internal,
        'avg_external': avg_external,
        'marks_avg': marks_avg,
        'notes': notes,
        'notices': notices,
        'events': events,
        'subjects_count': subjects_count,
    }
    return render(request, 'student/dashboard.html', context)



@login_required
@role_required('student')
def attendance_page(request):
    attendance = Attendance.objects.filter(student=request.user)
    return render(request, 'student/attendance.html', {'attendance': attendance})


@login_required
@role_required('student')
def marks_page(request):
    marks = Marks.objects.filter(student=request.user)
    return render(request, 'student/marks.html', {'marks': marks})


@login_required
@role_required('student')
def notes_page(request):
    notes = Note.objects.all()
    return render(request, 'student/notes.html', {'notes': notes})


@login_required
@role_required('student')
def notices_page(request):
    notices = Notice.objects.all().order_by('-posted_at')
    return render(request, 'student/notices.html', {'notices': notices})
