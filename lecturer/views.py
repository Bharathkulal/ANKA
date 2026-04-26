from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from core.models import Attendance, Note, Marks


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
