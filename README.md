# Minimal Django E-commerce Store

Quick start:

1. Create a virtualenv and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Run migrations and create a superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

3. Run the dev server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ to view the store.
