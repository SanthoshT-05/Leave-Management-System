# Leave Management System Backend

## Project Overview

The Leave Management System Backend is a RESTful API built using FastAPI to automate employee leave management. It provides secure authentication, role-based authorization, leave request management, profile management, and administrative approval workflows.

---

## Features

### Authentication
- User Registration
- User Login (OAuth2 + JWT)
- Current User
- Change Password
- Forgot Password
- Logout

### Employee
- Apply Leave
- View Leave History
- Update Leave
- Delete Leave
- Profile Management
- Dashboard

### Administrator
- View All Leave Requests
- Approve Leave
- Reject Leave
- Dashboard

---

## Technology Stack

- Python
- FastAPI
- SQLAlchemy ORM
- MySQL
- JWT Authentication
- OAuth2 Password Flow
- bcrypt Password Hashing
- Pydantic
- Swagger UI

---

## Project Structure

```
Leave Management System
│
├── app
│   ├── auth
│   ├── dependencies
│   ├── models
│   ├── routers
│   ├── schemas
│   ├── uploads
│   ├── database.py
│   └── main.py
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure `.env`

```env
DATABASE_URL=mysql+pymysql://username:password@localhost/leave_management

SECRET_KEY=your_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Run the application

```bash
uvicorn app.main:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## API Modules

### Authentication

- POST /auth/register
- POST /auth/login
- GET /auth/me
- PUT /auth/change-password
- PUT /auth/forgot-password
- POST /auth/logout

### Leave Management

- POST /leave/apply
- GET /leave/my-leaves
- PUT /leave/update/{leave_id}
- DELETE /leave/delete/{leave_id}

### Admin

- GET /admin/leaves
- PUT /admin/approve/{leave_id}
- PUT /admin/reject/{leave_id}

### Profile

- GET /profile/me
- PUT /profile/update

### Dashboard

- GET /dashboard/employee
- GET /dashboard/admin

---

## Security

- OAuth2 Password Flow
- JWT Authentication
- bcrypt Password Hashing
- Role-Based Authorization

---

## Developed Using

FastAPI + MySQL + SQLAlchemy ORM + JWT