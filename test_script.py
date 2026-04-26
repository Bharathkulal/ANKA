import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anka_project.settings')
django.setup()

from accounts.models import User
User.objects.filter(email='102@anka.com').delete()
u2 = User.objects.create(email='102@anka.com', name='Test')
print(type(u2.id))
print(u2.id)
