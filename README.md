# Blogicum

Blogicum is a Django blog platform with user profiles, post creation/editing,
comments, pagination, custom error pages, admin-managed categories and
locations, image uploads, and email file backend support.

## Stack

- Python
- Django
- SQLite
- Pytest

## Project Layout

The Django entry point is inside the `blogicum/` folder:

```text
django_sprint4-main/
  blogicum/
    manage.py
```

Because of that, from the repository root you should run commands as:

```bat
python blogicum\manage.py <command>
```

Or move into the `blogicum` folder and use short commands:

```bat
cd blogicum
python manage.py <command>
```

## Quick Start

Open `cmd` in the repository root and run:

```bat
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python blogicum\manage.py migrate
python blogicum\manage.py runserver
```

If `pip install -r requirements.txt` fails on Windows because of a certificate
path issue, run:

```bat
python -m pip install -r requirements.txt --cert venv\Lib\site-packages\pip\_vendor\certifi\cacert.pem
```

Open in browser:

```text
http://127.0.0.1:8000/
```

## If You Are Already In The Folder With `manage.py`

Run short commands:

```bat
python manage.py migrate
python manage.py runserver
```

## Admin Panel

Create a superuser:

```bat
python blogicum\manage.py createsuperuser
```

Then open:

```text
http://127.0.0.1:8000/admin/
```

## Demo Data

If you want to load the included fixtures:

```bat
cd blogicum
python manage.py loaddata db.json
```

## Tests

Run all Praktikum tests from the repository root:

```bat
python -m pytest tests -q
```

## Notes

- The project uses `Europe/Moscow` time zone.
- Sent emails are stored in `blogicum/sent_emails/`.
- Media files are stored in `blogicum/media/`.
