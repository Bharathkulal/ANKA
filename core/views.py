from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import Attendance, Marks, Note, Notice, CalendarEvent


def serialize_attendance(qs):
    return [{'id': a.id, 'student': str(a.student), 'subject': a.subject, 'date': a.date.isoformat(), 'status': a.status} for a in qs]


@require_http_methods(['GET'])
def attendance_api(request):
    student_id = request.GET.get('student_id')
    if student_id:
        qs = Attendance.objects.filter(student_id=student_id)
    else:
        qs = Attendance.objects.all()
    return JsonResponse({'attendance': serialize_attendance(qs)})


@require_http_methods(['GET'])
def marks_api(request):
    student_id = request.GET.get('student_id')
    if student_id:
        qs = Marks.objects.filter(student_id=student_id)
    else:
        qs = Marks.objects.all()
    data = [{'id': m.id, 'student': str(m.student), 'subject': m.subject, 'internal': m.internal, 'external': m.external, 'total': m.total} for m in qs]
    return JsonResponse({'marks': data})


@require_http_methods(['GET'])
def notes_api(request):
    qs = Note.objects.all()
    data = [{'id': n.id, 'subject': n.subject, 'file_url': n.file.url if n.file else ''} for n in qs]
    return JsonResponse({'notes': data})
