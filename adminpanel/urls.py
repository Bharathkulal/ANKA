from django.urls import path
from . import views

app_name = 'adminpanel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.admin_login, name='login'),
    path('students/', views.students_view, name='students'),
    path('lecturers/', views.lecturers_view, name='lecturers'),
    path('classes/', views.classes_view, name='classes'),
    path('attendance/', views.attendance_view, name='attendance'),
    path('reports/', views.reports_view, name='reports'),
    path('defaulters/', views.defaulters_view, name='defaulters'),
    path('notifications/', views.notifications_view, name='notifications'),
    path('settings/', views.settings_view, name='settings'),
]
