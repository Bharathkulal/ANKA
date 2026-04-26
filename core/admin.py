from django.contrib import admin
from .models import Attendance, Marks, Note, Notice, Circular, CalendarEvent


admin.site.register(Attendance)
admin.site.register(Marks)
admin.site.register(Note)
admin.site.register(Notice)
admin.site.register(Circular)
admin.site.register(CalendarEvent)
