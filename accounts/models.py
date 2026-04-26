from django.db import models
from djongo import models as djongo_models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class UserManager(BaseUserManager):
    def create_user(self, email, name, role='student', password=None, **extra_fields):
        if not email:
            raise ValueError('Users must have an email address')
        email = self.normalize_email(email)
        user = self.model(email=email, name=name, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, name, role='admin', password=password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    class FlexibleObjectIdField(djongo_models.ObjectIdField):
        def to_python(self, value):
            try:
                return super(FlexibleObjectIdField, self).to_python(value)
            except Exception:
                return value

        def get_prep_value(self, value):
            try:
                return super(FlexibleObjectIdField, self).get_prep_value(value)
            except Exception:
                return value

        def value_to_string(self, obj):
            val = self.value_from_object(obj)
            try:
                return str(val)
            except Exception:
                return repr(val)

    _id = FlexibleObjectIdField(primary_key=True)
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('lecturer', 'Lecturer'),
        ('principal', 'Principal'),
        ('admin', 'Admin'),
    )

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return f"{self.name} <{self.email}>"
