# AgriCore Backend - Authentication & Authorization System

This is the secure backend for the AgriCore platform, built using **Django Rest Framework** and **SimpleJWT**.

## Features
- **JWT Authentication:** Secure login with Access and Refresh tokens.
- **Role-Based Access Control (RBAC):** Distinct permissions for `ADMIN` and `CUSTOMER`.
- **Google Social Login:** Integration with Google OAuth2.
- **Token Blacklisting:** Secure logout functionality.

## Tech Stack
- Django & Django Rest Framework
- SimpleJWT (JSON Web Tokens)
- SQLite (Database)
- PostCSS / Google Auth Library

## How to Run
1. Clone the repo: `git clone <your-url>`
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create a superuser: `python manage.py createsuperuser`
5. Start server: `python manage.py runserver`

## API Endpoints
- `POST /api/register/` - Register a new Customer.
- `POST /api/login/` - Standard Login (returns JWT).
- `POST /api/google-login/` - Social Auth via Google.
- `GET /api/admin-data/` - Restricted to Admins.
- `GET /api/customer-data/` - Restricted to Customers.