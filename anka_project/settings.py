import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'replace-me-with-a-secure-key'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts',
    'core',
    'student',
    'lecturer',
    'principal',
    'adminpanel',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'anka_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'anka_project.wsgi.application'

# MongoDB via Djongo
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'naac_db',
        'CLIENT': {
                'host': 'mongodb://127.0.0.1:27017/'
        }
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = 'accounts.User'

LOGIN_URL = '/login/'

# Use PickleSerializer for sessions in development when using Djongo/MongoDB.
# This preserves non-JSON types (like ObjectId) in session data so Django's
# authentication can load the user by primary key correctly. Do NOT enable
# this in untrusted production environments without understanding the risks.
SESSION_SERIALIZER = 'django.contrib.sessions.serializers.PickleSerializer'

# Use a custom authentication backend that can convert 24-char hex session IDs
# back to MongoDB ObjectId so the user can be loaded when the session stores
# the PK as a string (common when using djongo). The default backend is kept
# as a fallback.
AUTHENTICATION_BACKENDS = [
    'accounts.backends.DjongoModelBackend',
    'django.contrib.auth.backends.ModelBackend',
]
