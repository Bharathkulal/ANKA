# ANKA – Smart Academic Tracking System

This repository is a starter Django project that connects to MongoDB (via Djongo) and includes apps for `accounts`, `core`, `student`, `lecturer`, `principal`, and `adminpanel`.

Quick start
1. Install MongoDB and make sure it's running on `mongodb://localhost:27017`.
2. Create and activate a Python virtualenv.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run migrations and create a superuser:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

Notes
- Configure `SECRET_KEY` in `anka_project/settings.py` for production.
- This scaffold provides core models, basic role-based redirects and dashboards. Expand views, forms and APIs as needed.
