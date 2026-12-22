# NeedBridge – Real-Time Essential Resource Connection Platform

A structured MVP with a separate Bootstrap frontend and Django REST Framework backend.

## Requirements
- Python 3.11+ (Python 3.14 may require compatible package versions; use the requirements file)
- VS Code
- MySQL 8 (optional; SQLite is configured by default for easiest first run)

## 1. Backend setup (Windows PowerShell)
```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Backend: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/
API root: http://127.0.0.1:8000/api/

## 2. Frontend setup
Open a second terminal:
```powershell
cd frontend
py -m http.server 5500
```
Frontend: http://127.0.0.1:5500/

The frontend uses Bootstrap 5 from its official CDN and connects to `http://127.0.0.1:8000/api/`.

## Roles
- requester: create and track requests
- provider: submit resources; own resources visible to admin pending approval
- volunteer: submit resources and help manage deliveries
- admin: Django admin reviews and approves/rejects resources and requests

## Resource approval
Provider and volunteer resource submissions are created as `PENDING`. Only admin-approved resources are returned in the public resource listing. Admin can approve/reject resources in Django admin.

## API endpoints
- POST `/api/auth/register/`
- POST `/api/auth/login/`
- GET `/api/auth/me/`
- GET `/api/categories/`
- GET/POST `/api/resources/`
- GET/POST `/api/requests/`
- GET `/api/requests/<id>/`
- POST `/api/requests/<id>/accept/`
- PATCH `/api/requests/<id>/status/`
- POST `/api/reports/`
- GET `/api/dashboard/`
- GET `/api/admin/flagged-requests/`

Use `Authorization: Token <token>` for authenticated endpoints.

## Notes
This is a development MVP, not a production emergency-response service. OTP delivery, identity verification, live GPS tracking, WebSocket notifications, and advanced fraud scoring require separately configured services and additional testing. Do not use this app to coordinate regulated medical supplies or blood without authorized professional oversight.
