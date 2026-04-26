from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from datetime import datetime
from django.middleware.csrf import get_token
from django.http import JsonResponse, HttpResponseForbidden
from django.conf import settings

from accounts.models import User

try:
    from student.models import Student
except Exception:
    Student = None


def _parse_dob(dob_str):
    if not dob_str:
        return None
    formats = ['%d-%m-%Y', '%d/%m/%Y', '%Y-%m-%d', '%d-%m-%y', '%d/%m/%y']
    for fmt in formats:
        try:
            return datetime.strptime(dob_str.strip(), fmt).date()
        except Exception:
            continue
    return None


def login_view(request):
    if request.method == 'POST':
        rollnumber = request.POST.get('rollnumber')
        password = request.POST.get('password')

        # Try student auth by roll number + DOB (password field used for DOB)
        dob = _parse_dob(password)
        if rollnumber and dob and Student is not None:
            try:
                student = Student.objects.filter(roll_number=str(rollnumber), dob=dob).first()
            except Exception:
                student = None

            if student:
                user = student.user
                if not user:
                    email = f"{rollnumber}@anka.com"
                    user, created = User.objects.get_or_create(email=email, defaults={'name': student.name or str(rollnumber), 'role': 'student'})
                    student.user = user
                    student.save()
                user.backend = 'django.contrib.auth.backends.ModelBackend'
                login(request, user)
                return redirect('student:dashboard')

            # If student not found, create a minimal record on-the-fly for testing convenience
            try:
                email = f"{rollnumber}@anka.com"
                user, created = User.objects.get_or_create(email=email, defaults={'name': f"Student {rollnumber}", 'role': 'student'})
                if created:
                    user.set_unusable_password()
                    user.save()
                if Student is not None:
                    Student.objects.create(user=user, roll_number=str(rollnumber), name=user.name, dob=dob)
                user.backend = 'django.contrib.auth.backends.ModelBackend'
                login(request, user)
                return redirect('student:dashboard')
            except Exception:
                pass

        # Fallback: standard authentication (email/password)
        user = authenticate(request, username=rollnumber, password=password)
        if user:
            login(request, user)
            if user.role == 'student':
                return redirect('student:dashboard')
            if user.role == 'lecturer':
                return redirect('lecturer:dashboard')
            if user.role == 'principal':
                return redirect('principal:dashboard')
            if user.role == 'admin':
                return redirect('adminpanel:dashboard')
            return redirect('accounts:login')
        else:
            # Ensure CSRF cookie present when re-rendering form after POST
            try:
                get_token(request)
            except Exception:
                pass
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})
    # Ensure a CSRF token cookie is set on GET so the form's token matches
    try:
        get_token(request)
    except Exception:
        pass
    return render(request, 'accounts/login.html')


def csrf_debug(request):
    """Development helper: show CSRF cookie and token values.

    Only enabled when DEBUG=True. Returns JSON with the token and cookie
    so you can compare what's sent in the form and what's stored in cookies.
    """
    if not settings.DEBUG:
        return HttpResponseForbidden('Not allowed')

    token = get_token(request)
    cookie_token = request.COOKIES.get('csrftoken')
    data = {
        'cookie_token': cookie_token,
        'generated_token': token,
        'http_cookie_header': request.META.get('HTTP_COOKIE')
    }
    resp = JsonResponse(data)
    # ensure cookie is set in response for debugging convenience
    try:
        resp.set_cookie('csrftoken', token)
    except Exception:
        pass
    return resp


@login_required
def logout_view(request):
    logout(request)
    return redirect('accounts:login')
