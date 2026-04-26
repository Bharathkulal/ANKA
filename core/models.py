from django.db import models
from django.conf import settings


class Attendance(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=(('present', 'Present'), ('absent', 'Absent')))

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.date}"


class Marks(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    internal = models.FloatField(default=0)
    external = models.FloatField(default=0)

    @property
    def total(self):
        return (self.internal or 0) + (self.external or 0)


class Note(models.Model):
    subject = models.CharField(max_length=100)
    file = models.FileField(upload_to='notes/')
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)


class Notice(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    posted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    posted_at = models.DateTimeField(auto_now_add=True)


class Circular(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='circulars/')
    posted_at = models.DateTimeField(auto_now_add=True)


class CalendarEvent(models.Model):
    event_name = models.CharField(max_length=255)
    date = models.DateField()
    description = models.TextField(blank=True)
