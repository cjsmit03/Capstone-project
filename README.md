# News Application

A Django-based News Application developed as part of the HyperionDev Django Capstone Project.

This application provides a role-based news publishing platform where journalists create articles and newsletters, editors create publishers and approve content, and readers subscribe to publishers to receive notifications whenever new articles are published.

---

# Features

- Custom user model
- Role-based authentication system
- Publisher management
- Article management
- Newsletter management
- Article approval workflow
- Email notifications
- Django signals
- Django REST Framework (DRF)
- JWT authentication
- MariaDB database support
- Automated unit testing
- Sphinx documentation
- Docker support

---

# System Overview

The application uses three roles:

- Readers consume content and subscribe to publishers and journalists.
- Journalists create articles and newsletters.
- Editors manage publishers and approve articles before publication.

This approval process ensures that only reviewed content becomes visible to readers.

---

# Technologies Used

- Python 3
- Django
- Django REST Framework
- Simple JWT
- MariaDB
- Requests
- HTML5
- Bootstrap
- Sphinx
- Docker

---

# Repository

Repository URL:

```text
https://github.com/cjsmit03/Capstone-project.git
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/cjsmit03/Capstone-project.git
cd Capstone-project
```

---

## Create a virtual environment

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Install the required packages

```bash
pip install -r requirements.txt
```

---

# Database Configuration (MariaDB)

Log in to MariaDB:

```bash
mysql -u root -p
```

Create the database:

```sql
CREATE DATABASE newsdb;
```

Create a database user:

```sql
CREATE USER 'newsuser'@'localhost'
IDENTIFIED BY 'password123';

GRANT ALL PRIVILEGES ON newsdb.* TO 'newsuser'@'localhost';

FLUSH PRIVILEGES;
```

---

Update the database configuration inside:

```text
news_project/settings.py
```

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "newsdb",
        "USER": "newsuser",
        "PASSWORD": "password123",
        "HOST": "127.0.0.1",
        "PORT": "3306",
    }
}
```

Run the migrations:

```bash
python manage.py migrate
```

---

# Create an Administrator Account

```bash
python manage.py createsuperuser
```

---

# Running the Application

Start the Django development server:

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

---

# Docker Support

The project includes a Docker configuration that automatically installs dependencies, copies the application files, and collects static files.

## Build the image

```bash
sudo docker build -t news-application .
```

---

## Run the container

```bash
sudo docker run --network host news-application
```

Open your browser:

```text
http://127.0.0.1:8000/
```

---

### Docker Notes

- MariaDB must already be running on the host machine.
- The database host is configured as `127.0.0.1`.
- Static files are collected automatically during the build process.
- The application exposes port `8000`.

---

# Sphinx Documentation

Generate the documentation:

```bash
make -C docs html
```

The generated documentation will be available in:

```text
docs/build/html
```

---

# User Roles

## Reader

- View approved articles
- View newsletters
- View articles contained in newsletters
- Subscribe to publishers
- Subscribe to journalists

## Journalist

- Create articles
- Edit their own articles
- Delete their own articles
- Create newsletters
- Edit their own newsletters
- Delete their own newsletters

## Editor

- Create publishers
- Review submitted articles
- Edit articles and newsletters
- Approve articles
- Manage newsletters
- Delete newsletters

---

# Article Approval Workflow

1. Editors create publishers.

2. Editors assign journalists to publishers.

3. Journalists create articles and newsletters.

4. Journalists assign publishers to articles.

5. Editors review submitted articles.

6. Editors may edit, delete, or approve articles.

7. Only approved articles are visible to readers.

8. Readers subscribe to publishers and journalists.

9. Email notifications are sent automatically when an article is approved.

---

# REST API

## JWT Authentication

| Method | Endpoint |
|------|------|
| POST | `/api/token/` |
| POST | `/api/token/refresh/` |

---

## Article Endpoints

| Method | Endpoint | Description |
|------|------|------|
| GET | `/api/articles/` | Retrieve all articles |
| GET | `/api/articles/<id>/` | Retrieve a specific article |
| GET | `/api/articles/subscribed/` | Retrieve subscribed articles |
| POST | `/api/articles/` | Create an article |
| PUT | `/api/articles/<id>/` | Update an article |
| DELETE | `/api/articles/<id>/` | Delete an article |

---

# Running the Tests

Execute all tests:

```bash
python manage.py test
```

---

# Branch Structure

| Branch | Description |
|------|------|
| `main` | Main application code |
| `docs` | Sphinx documentation |
| `container` | Docker implementation |

---

# Project Structure

```text
Capstone-project/
│
├── manage.py
├── requirements.txt
├── README.md
├── Dockerfile
├── .dockerignore
├── .gitignore
├── capstone.txt
├── docs/
│
├── news/
├── news_project/
├── static/
└── templates/
```

---

# Future Improvements

- Search functionality
- Article categories
- Rich text editor support
- User profile pages
- Image uploads
- Pagination
- Cloud deployment

---

# Author

**CJ Smit**

HyperionDev Django Capstone Project

GitHub:

```text
https://github.com/cjsmit03
```
