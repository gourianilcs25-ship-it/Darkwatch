DarkWatch Backend (Flask)

Setup:

```bash
cd Backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python seed.py
python app.py
```

Important files:
- `app.py` - app factory and entrypoint
- `models.py` - database models
- `routes.py` - API endpoints
- `seed.py` - seeds example data

Environment:
- Optional: set `DATABASE_URL`, `JWT_SECRET_KEY`, `SECRET_KEY`

API:
- `POST /api/auth/register` {username,email,password}
- `POST /api/auth/login` {username,password} -> {access_token}
- Protected routes require `Authorization: Bearer <token>`

Admin endpoints (requires admin JWT):
- `GET /api/admin/users` - list users
- `POST /api/admin/users` - create user {username,email,password,role}
- `DELETE /api/admin/users/<id>` - delete user

Export and AI:
- `GET /api/reports/export_csv/<dataset>` - download CSV for `threats|leaks|iocs`
- `POST /api/ai/analyze` - AI analysis stub (form field `text`)

Docker:
Build and run with:
```
docker-compose up --build
```
