from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('debug-user/', views.debug_user, name='debug_user'),
    path('csrf-debug/', views.csrf_debug, name='csrf_debug'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.login_view, name='root'),
]
