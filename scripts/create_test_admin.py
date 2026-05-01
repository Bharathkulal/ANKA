#!/usr/bin/env python3
"""
Create or reset a test admin user for local development.

Usage:
  python scripts/create_test_admin.py --email admin@test.anka --password AdminPass123

Defaults:
  email: admin@test.anka
  password: AdminPass123
"""
import os
import sys
import argparse


def setup_django():
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anka_project.settings')
    try:
        import django
        django.setup()
    except Exception as e:
        print('Failed to setup Django:', e)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description='Create or reset a test admin user')
    parser.add_argument('--email', default='admin@test.anka', help='Email for test admin')
    parser.add_argument('--password', default='AdminPass123', help='Password for test admin')
    parser.add_argument('--name', default='Admin User', help='Name for test admin')
    args = parser.parse_args()

    setup_django()

    try:
        from accounts.models import User
    except Exception as e:
        print('Failed to import User model:', e)
        sys.exit(1)

    email = args.email
    password = args.password
    name = args.name

    user, created = User.objects.get_or_create(email=email, defaults={'name': name, 'role': 'admin'})
    if created:
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print(f'Created admin user: {email} (password: {password})')
    else:
        user.set_password(password)
        user.role = 'admin'
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print(f'Updated admin user: {email} (password reset to: {password})')

    print('\nNow you can login at: http://localhost:8000/adminpanel/login/ using:')
    print(f'  Email: {email}')
    print(f'  Password: {password}')


if __name__ == '__main__':
    main()
