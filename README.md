# News Application

A Django-based News Application developed as part of the HyperionDev Django Capstone Project.

This application provides a role-based news publishing platform where journalists create articles and newsletters, editors create publishers and approve content, and readers subscribe to publishers to receive email notifications when new articles are published.

---

# Features

- Custom User model
- Role-based authentication
    - Reader
    - Journalist
    - Editor
- Publisher management
- Article management
- Newsletter management
- Article approval workflow
- Email notifications
- Django Signals
- Django REST Framework API
- JWT Authentication
- MariaDB database support
- Automated unit tests
- Sphinx documentation
- Docker support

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

## Create a virtual environment

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python
python -m venv venv
venv\Scripts\activate
```

## Install the required packages

```bash
pip install -r requirements.txt
```

---

# Database Configuration (MariaDB)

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

Update your database configuration inside:

```text
news_project/settings.py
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

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

---

# Docker Support

## Build the image

```bash
docker build -t news-application .
```

## Run the container

```bash
docker run -p 8000:8000 news-application
```

---

# Sphinx Documentation

Generate the documentation:

```bash
make -C docs html
```

The generated files will be placed in:

```text
docs/build/html
```

---

# User Roles

## Reader

- View approved articles
- View newsletters
- Subscribe to publishers

## Journalist

- Create articles
- Edit their own articles
- Delete their own articles
- Create newsletters
- Edit their own newsletters

## Editor

- Create publishers
- Assign journalists and editors to publishers
- Review submitted articles
- Approve articles
- Manage newsletters

---

# Workflow

1. Editors create publishers.
2. Editors assign journalists to publishers.
3. Journalists create articles and newsletters.
4. Journalists assign publishers to articles.
5. Editors review and approve articles.
6. Readers subscribe to publishers.
7. Email notifications are sent to subscribers.

---

# REST API

## JWT Authentication

```text
POST /api/token/
POST /api/token/refresh/
```

---

## Article Endpoints

| Method | Endpoint | Description |
|----------|------------|-------------|
| GET | `/api/articles/` | List articles |
| GET | `/api/articles/<id>/` | Retrieve an article |
| GET | `/api/articles/subscribed/` | View subscribed articles |
| POST | `/api/articles/` | Create an article |
| PUT | `/api/articles/<id>/` | Update an article |
| DELETE | `/api/articles/<id>/` | Delete an article |

---

# Running the Tests

```bash
python manage.py test
```

---

# Branch Structure

```text
main
docs
container
```

---

# Project Structure

```text
News-Application/
│
├── manage.py
├── requirements.txt
├── README.md
├── Dockerfile
├── .dockerignore
├── docs/
├── capstone.txt
├── .gitignore
│
├── news/
├── news_project/
└── templates/
```

---

# Future Improvements

- Search functionality
- Article categories and tags
- Rich text editor support
- User profile pages
- Image uploads
- Pagination and filtering
- Cloud deployment

---

# Author

CJ Smit

HyperionDev Django Capstone Project

GitHub: https://github.com/cjsmit03
