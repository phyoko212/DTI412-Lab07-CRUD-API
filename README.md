# EventHub Django REST API

**Student ID:** 240702404718  
**Student Name:** PHYO KO KO

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Main API Routes

- `/api/users/`
- `/api/categories/`
- `/api/events/`
- `/api/events/active/`
- `/api/events/low-price-or-webdev/`
- `/api/events/over-capacity/`
- `/api/registrations/`

The custom user model uses email as the authentication username. Event detail queries use `select_related` and `prefetch_related`; over-capacity and attendee-count queries use ORM annotations and `F` expressions.
