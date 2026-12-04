
# Django Blog Application with Authentication

## Project Overview
The Daily Note is a Django-based blog application.
It allows users to view blog posts, create posts,
comment on posts, and manage their accounts.

## Features
- User Registration
- User Login and Logout
- Password Validation
- User Profile Page
- Authentication and Authorization
- Protected Profile Access
- Blog Post Management
- Comment Management
- Responsive HTML and CSS Design

## Technologies Used
- Python
- Django
- HTML5
- CSS3
- SQLite
- Bootstrap (if used)

## Project Structure
django_blog_project/
    accounts/
    blog/
    config/
    manage.py
    requirements.txt
    README.md

## Installation

1. Clone the repository.
2. Navigate to the project directory.
3. Create a virtual environment.
4. Install dependencies:

   pip install -r requirements.txt

5. Apply migrations:

   python manage.py migrate

6. Start the development server:

   python manage.py runserver

7. Open http://127.0.0.1:8000/

## Authentication URLs
- /accounts/register/
- /accounts/login/
- /accounts/logout/
- /accounts/profile/

## Database
SQLite is used as the database.

## Developer
Bhavesh Khobre
