from django.urls import path
from . import views

urlpatterns = [
    path('attendance/', views.attendance_api, name='attendance_api'),
    path('marks/', views.marks_api, name='marks_api'),
    path('notes/', views.notes_api, name='notes_api'),
]
