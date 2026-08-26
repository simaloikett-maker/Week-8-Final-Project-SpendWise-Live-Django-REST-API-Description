# SpendWise Live Django REST API

A Django REST Framework backend for the SpendWise expense dashboard. Expenses are persisted as database rows, authenticated with token login, and scoped to the logged-in owner.

## Features

- `Expense` model with amount, description, category, created timestamp, and owner.
- Token login at `POST /api/login/`.
- Authenticated CRUD at `/api/expenses/` through a DRF `ModelViewSet` and `DefaultRouter`.
- Owner-only querysets and server-side owner assignment on create.
- Filtering: `/api/expenses/?category=food`.
- Search: `/api/expenses/?search=coffee`.
- Ordering: `/api/expenses/?ordering=-amount` or `?ordering=created_at`.
- Page-number pagination with `count`, `next`, `previous`, and `results`.
- CORS support for the static SpendWise front end.

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Create test users in the Django shell or admin. The front end expects username/password credentials and calls `http://127.0.0.1:8000/api` by default. For a deployed API, set `window.SPENDWISE_API_URL` before loading `script.js` or change the constant in the front-end script.

## API Examples

```bash
curl -X POST http://127.0.0.1:8000/api/login/ -H "Content-Type: application/json" -d "{\"username\":\"amara\",\"password\":\"password\"}"
curl http://127.0.0.1:8000/api/expenses/ -H "Authorization: Token <token>"
curl "http://127.0.0.1:8000/api/expenses/?category=food&search=coffee&ordering=-amount" -H "Authorization: Token <token>"
curl http://127.0.0.1:8000/api/expenses/ -H "Authorization: Token <token>" -H "Content-Type: application/json" -d "{\"description\":\"Coffee\",\"amount\":4.50,\"category\":\"food\"}"
```

Without a token, the protected expenses endpoint returns `401 Unauthorized`. The `owner` field is read-only and always comes from `request.user`.

## Front End

The parent project contains the connected `index.html`, `script.js`, and `style.css`. Serve it over HTTP because ES modules and API requests should not be tested from a `file://` URL:

```bash
python -m http.server 5500 --directory ..
```

Open `http://127.0.0.1:5500`. Sign in, add an expense, and refresh the second user's token to verify isolation.

## Testing Checklist

1. Create two users and tokens.
2. Create an expense with each token.
3. Confirm each `GET /api/expenses/` returns only that user's rows.
4. Check category, search, ordering, and pagination query parameters.
5. Call the endpoint without `Authorization` and confirm `401`.
6. Record the dashboard walkthrough: login, add expense without reload, switch user, and show the different list.

## Demo Recording

Record an under-three-minute screen walkthrough using the sequence in the testing checklist. Store a video link in the final submission; credentials should be demo-only and never committed.
