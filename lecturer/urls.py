from django.urls import path
from . import views

app_name = 'lecturer'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
]
