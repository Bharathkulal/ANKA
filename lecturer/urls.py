from django.urls import path
from . import views

app_name = 'lecturer'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('attendance/', views.take_attendance, name='attendance'),
    path('students/', views.students_view, name='students'),
    path('defaulters/', views.defaulters_view, name='defaulters'),
]
