# Adapter: Django
| Need | Command |
|---|---|
| Unit tests | `python manage.py test` (or `pytest`) |
| Migrations | `python manage.py makemigrations --check --dry-run`; apply `python manage.py migrate`; rollback `python manage.py migrate <app> <previous>` |
| Deploy checks | `python manage.py check --deploy` |
| Dependency audit | `pip-audit` |
/unslop hints: views without `login_required`/permission classes; `DEBUG = True` or `ALLOWED_HOSTS = ['*']` in production settings; `.objects.all()` without tenant filter in multi-tenant apps; raw SQL string formatting; unused apps in `INSTALLED_APPS`; `except Exception: pass`.
