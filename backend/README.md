# Smart Comments – Backend

Django REST API for the Smart Comments application.

## Tech Stack
- Python 3.13+
- Django
- Django REST Framework
- PostgreSQL (SQLite for local dev)

## Responsibilities
- Manage posts and comments
- Classify comments on creation
- Flag comments requiring moderation
- Expose REST APIs for frontend consumption

## Project Structure
- `models.py` – Domain models (`Post`, `Comment`)
- `services/` – Business logic (classification, comment creation)
- `views.py` – Thin API views
- `serializers.py` – API contracts

## Setup (Local)

```bash
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
