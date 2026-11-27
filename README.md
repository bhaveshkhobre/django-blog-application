# The Daily Note — Django Blog Application

A responsive blog application built with Django. Visitors can browse posts, open a post's detail page, publish a new post, and add comments.

## Features
- List all blog posts, newest first.
- View an individual post and its comments.
- Create a post with a title, author name, and content.
- Add comments to a post.
- Django admin interface for managing posts and comments.
- Responsive HTML templates and CSS for desktop and mobile screens.
- SQLite database for local development.

## Project structure

```text
django_blog_project/
├── blog/
│   ├── migrations/
│   ├── static/blog/css/style.css
│   ├── templates/blog/
│   │   ├── base.html
│   │   ├── post_list.html
│   │   ├── post_detail.html
│   │   └── post_form.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.10 or newer
- pip

## Setup and run

1. Extract the ZIP and open a terminal in the project directory.
2. Create a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create the database tables:
   ```bash
   python manage.py makemigrations blog
   python manage.py migrate
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```
6. Open **http://127.0.0.1:8000/** in your browser.

## Optional: Django admin
Create an administrator account with `python manage.py createsuperuser`, then visit **http://127.0.0.1:8000/admin/**.

## Main URL patterns
- `/` — list all posts
- `/posts/new/` — create a post
- `/posts/<id>/` — view a post and add comments
- `/admin/` — Django administration

## Models
- **Post:** title, content, author, published date, and updated date.
- **Comment:** related post, commenter name, comment body, and creation date.

## Notes
This project is configured for local development. Before deploying it publicly, set a secure environment-based `SECRET_KEY`, set `DEBUG = False`, configure `ALLOWED_HOSTS`, and use a production-ready database and static-file setup. The included CSS imports Google Fonts; the layout remains readable if the font service is unavailable.
