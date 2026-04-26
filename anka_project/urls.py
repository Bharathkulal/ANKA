from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Root URLs handled by accounts app (login by roll number + DOB)
    path('', include('accounts.urls')),
    path('student/', include('student.urls')),
    path('lecturer/', include('lecturer.urls')),
    path('principal/', include('principal.urls')),
    path('adminpanel/', include('adminpanel.urls')),
    path('api/', include('core.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
