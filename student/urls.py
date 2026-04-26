from django.urls import path
from . import views

app_name = 'student'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('attendance/', views.attendance_page, name='attendance'),
    path('marks/', views.marks_page, name='marks'),
    path('notes/', views.notes_page, name='notes'),
    path('notices/', views.notices_page, name='notices'),
]
