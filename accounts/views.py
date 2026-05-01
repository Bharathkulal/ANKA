from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from datetime import datetime
from django.middleware.csrf import get_token
from django.http import JsonResponse, HttpResponseForbidden
from django.conf import settings
import logging
import re

from accounts.models import User

try:
    from student.models import Student
except Exception:
    Student = None

logger = logging.getLogger(__name__)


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
    # detect a 'next' URL (login redirect) and provide a role hint to the template
    next_url = request.GET.get('next') or request.POST.get('next') or ''
    role_hint = None
    try:
        if isinstance(next_url, str) and '/lecturer' in next_url:
            role_hint = 'lecturer'
    except Exception:
        role_hint = None

    if request.method == 'POST':
        rollnumber = request.POST.get('rollnumber')
        password = request.POST.get('password')
        logger.debug('Login attempt for roll=%s, password_present=%s', rollnumber, bool(password))
        # Development debug trace: prints appear in the runserver console
        try:
            print(f"LOGIN_DEBUG: POST received - roll={rollnumber!r}, password_present={bool(password)}")
        except Exception:
            pass

        # Try student auth by roll number + DOB (password field used for DOB)
        dob = _parse_dob(password)

        # If the user typed something that looks like a DOB but parsing failed,
        # and a student with that roll exists, show a clearer error instead of
        # silently falling back to standard auth.
        if password and ('-' in password or '/' in password) and Student is not None and rollnumber:
            try:
                student_exists = Student.objects.filter(roll_number=str(rollnumber)).exists()
            except Exception:
                student_exists = False
                logger.exception('Error checking student existence for roll %s', rollnumber)
                try:
                    print(f"LOGIN_DEBUG: error checking student existence for roll {rollnumber}")
                except Exception:
                    pass
            try:
                print(f"LOGIN_DEBUG: student_exists={student_exists}, dob_parsed={bool(dob)}")
            except Exception:
                pass
            if student_exists and not dob:
                logger.info('DOB parse failed for roll %s; informing user', rollnumber)
                return render(request, 'accounts/login.html', {
                    'error': 'Invalid DOB format. Use DD-MM-YYYY or YYYY-MM-DD.',
                    'role_hint': role_hint,
                    'next': next_url
                })

        if rollnumber and dob and Student is not None:
            try:
                student = Student.objects.filter(roll_number=str(rollnumber), dob=dob).first()
            except Exception:
                student = None
            try:
                print(f"LOGIN_DEBUG: student lookup result: {bool(student)}")
            except Exception:
                pass

            if student:
                user = student.user
                if not user:
                    email = f"{rollnumber}@anka.com"
                    user, created = User.objects.get_or_create(email=email, defaults={'name': student.name or str(rollnumber), 'role': 'student'})
                    student.user = user
                    student.save()
                user.backend = 'accounts.backends.DjongoModelBackend'
                login(request, user)
                try:
                    print(f"LOGIN_DEBUG: student auth success, logged in user {user.email}")
                except Exception:
                    pass
                return redirect('student:dashboard')

            # If student not found, create a minimal record on-the-fly for convenience
            try:
                email = f"{rollnumber}@anka.com"
                user, created = User.objects.get_or_create(email=email, defaults={'name': f"Student {rollnumber}", 'role': 'student'})
                if created:
                    user.set_unusable_password()
                    user.save()
                if Student is not None:
                    try:
                        Student.objects.create(user=user, roll_number=str(rollnumber), name=user.name, dob=dob)
                    except Exception:
                        logger.exception('Failed to create Student record for user %s', email)
                user.backend = 'accounts.backends.DjongoModelBackend'
                login(request, user)
                try:
                    print(f"LOGIN_DEBUG: created fallback user and logged in {user.email}")
                except Exception:
                    pass
                return redirect('student:dashboard')
            except Exception:
                logger.exception('Failed to create or login user for roll %s', rollnumber)

        # Fallback: standard authentication (email/password)
        user = authenticate(request, username=rollnumber, password=password)
        if user:
            login(request, user)
            try:
                print(f"LOGIN_DEBUG: fallback authenticate succeeded for user {user.email}")
            except Exception:
                pass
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
            logger.info('Authentication failed for identifier: %s', rollnumber)
            try:
                print(f"LOGIN_DEBUG: authentication failed for identifier: {rollnumber}")
            except Exception:
                pass
            return render(request, 'accounts/login.html', {
                'error': 'Invalid credentials. If you use Roll Number + DOB, ensure DOB is in DD-MM-YYYY or YYYY-MM-DD format.',
                'role_hint': role_hint,
                'next': next_url
            })
    # Ensure a CSRF token cookie is set on GET so the form's token matches
    try:
        get_token(request)
    except Exception:
        pass
    return render(request, 'accounts/login.html', {'role_hint': role_hint, 'next': next_url})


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


def debug_user(request):
    """Temporary debug endpoint to inspect request.user and session keys.

    Only intended for local development.
    """
    user_pk = getattr(request.user, 'pk', None)
    try:
        user_pk = str(user_pk) if user_pk is not None else None
    except Exception:
        user_pk = None

    data = {
        'is_authenticated': getattr(request.user, 'is_authenticated', False),
        'user_pk': user_pk,
        'user_role': getattr(request.user, 'role', None),
        'session_keys': list(request.session.keys()),
    }
    return JsonResponse(data)


@login_required
def logout_view(request):
    logout(request)
    return redirect('accounts:login')
