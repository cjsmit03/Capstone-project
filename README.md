# News Application

## Overview

This project is a Django-based News Application developed as part of the HyperionDev Django Capstone Project.

The application allows journalists to create articles and newsletters, editors to review and approve submitted articles, and readers to subscribe to publishers or journalists. When an article is approved, subscribers are notified by email and the article is logged through an internal REST API endpoint.

---

## Features

- Custom User model
- Reader, Journalist and Editor roles
- Group-based permissions
- Publisher management
- Article management
- Newsletter management
- Article approval workflow
- Email notifications
- Django Signals
- Django REST Framework API
- JWT Authentication
- MariaDB database
- Automated unit tests

---

## Technologies

- Python 3
- Django
- Django REST Framework
- Simple JWT
- MariaDB
- Requests
- HTML
- Bootstrap

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/news_application.git
cd news_application
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## MariaDB Setup

Create the database:

```sql
CREATE DATABASE newsdb;
```

Create a database user:

```sql
CREATE USER 'newsuser'@'localhost'
IDENTIFIED BY 'password123';

GRANT ALL PRIVILEGES ON *.* TO 'newsuser'@'localhost';

FLUSH PRIVILEGES;
```

Update the Django database configuration in:

```
news_project/settings.py
```

Run migrations:

```bash
python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run the Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000
```

---

## Run Tests

```bash
python manage.py test news
```

---

## REST API

### Authentication

```
POST /api/token/
```

### Articles

```
GET    /api/articles/
GET    /api/articles/<id>/
GET    /api/articles/subscribed/

POST   /api/articles/
PUT    /api/articles/<id>/
DELETE /api/articles/<id>/
```

### Approval Endpoint

```
POST /api/approved/
```

---

## User Roles

### Reader

- View articles
- View newsletters
- Subscribe to publishers
- Subscribe to journalists

### Journalist

- Create articles
- Update own articles
- Create newsletters
- Edit own newsletters

### Editor

- Review submitted articles
- Approve articles
- Delete articles
- Edit newsletters

---

## Automated Testing

The project contains automated Django unit tests covering:

- Model creation
- REST API endpoints
- User authentication
- Newsletter functionality
- Mocked email sending
- Mocked REST API integration

Run:

```bash
python manage.py test news
```

---

## Author

CJ Smit

HyperionDev Django Capstone Project
