from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from accounts.models import User


@login_required
@role_required('admin')
def dashboard(request):
    users = User.objects.all().order_by('role')
    return render(request, 'adminpanel/dashboard.html', {'users': users})
