# The Daily Note – Django Blog Application

## 1. Project Overview

The Daily Note is a Django-based blog application that allows users to create, view, and manage blog posts. Users can register, log in, manage their profiles, and interact with posts through comments.

This project also focuses on **Performance Optimization and Caching Strategies in Django** to improve application responsiveness and reduce unnecessary database queries.

## 2. Features

### Core Features
- User Registration and Login
- User Logout
- Password Validation
- User Profile Management
- Authentication and Authorization
- Protected Profile Access
- Blog Post Creation and Management
- Comment Management
- Pagination
- Responsive HTML and CSS Design

### Performance Optimization Features
- Per-view caching using Django's `cache_page`
- Template fragment caching
- Low-level caching using Django's cache API
- Database query optimization using `select_related()`
- Database query optimization using `prefetch_related()`
- Cache invalidation after creating a new post
- Before-and-after performance testing

## 3. Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite
- Django Cache Framework
- Bootstrap (if used)

## 4. Performance Optimization Implementation

### 4.1 Cache Configuration

The project uses Django's LocMemCache backend.

Configuration in `config/settings.py`:

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'daily-note-cache',
        'TIMEOUT': 300,
    }
}
```

This stores cached data in local memory and uses a default timeout of 300 seconds.

### 4.2 Per-View Caching

The homepage uses Django's `cache_page` decorator.

```python
from django.views.decorators.cache import cache_page

@cache_page(60 * 5)
def post_list(request):
    # Homepage logic
    ...
```

This caches the complete HTTP response for five minutes.

### 4.3 Template Fragment Caching

Template fragment caching is implemented in `blog/templates/blog/post_list.html`.

```django
{% load cache %}

{% cache 300 homepage_posts posts.number %}
    <!-- Homepage post listing -->
{% endcache %}
```

This caches the selected template section for 300 seconds. The page number is included in the cache key so different pagination pages have separate cached fragments.

### 4.4 Low-Level Caching

Django's cache API is used to store and retrieve data.

```python
from django.core.cache import cache

cache.set('test_cache', 'Caching is working!', 60)

result = cache.get('test_cache')
```

This demonstrates storing and retrieving cached values.

### 4.5 Cache Invalidation

The cache is cleared after a new blog post is created.

```python
post = form.save()
cache.clear()
```

This prevents previously cached homepage content from remaining visible after a new post is published.

## 5. Database Query Optimization

### 5.1 Using select_related()

The optimized comments view uses `select_related('post')`.

```python
comments = Comment.objects.select_related('post').all()
```

It retrieves comments and their related posts using a SQL JOIN, reducing unnecessary database queries.

### 5.2 Using prefetch_related()

The post detail view uses:

```python
post = get_object_or_404(
    Post.objects.prefetch_related('comments'),
    pk=pk
)
```

This fetches related comments efficiently using a separate query and associates them with the post.

## 6. Performance Testing and Results

Performance was measured using Django's `CaptureQueriesContext` and Python's `perf_counter()`.

The following results were recorded during local testing.

### select_related() Performance Comparison

| Metric | Before | After |
|---|---:|---:|
| Average database queries | 3 | 1 |
| Average execution time | 0.00597 seconds | 0.00162 seconds |

**Result:** Database queries decreased by approximately 66.67%, while measured execution time decreased by approximately 72.82%.

### prefetch_related() Performance Comparison

| Metric | Before | After |
|---|---:|---:|
| Database queries | 2 | 2 |
| Execution time | 0.00899 seconds | 0.00730 seconds |

**Observation:** The query count remained the same because the current test dataset is small. The optimization becomes more beneficial when retrieving comments for multiple posts, avoiding a separate comments query for every post.

*Note: Execution times are local measurements and may vary depending on the system, database, and dataset.*

## 7. Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/bhaveshkhobre/django-blog-application.git
```

2. Navigate to the project directory:

```bash
cd django-blog-application/django_blog_project
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the application:

http://127.0.0.1:8000/

## 8. Important URLs

| URL | Description |
|---|---|
| `/` | Homepage |
| `/posts/new/` | Create a new post |
| `/posts/<id>/` | View a blog post |
| `/optimized-comments/` | View optimized comments |
| `/accounts/register/` | User registration |
| `/accounts/login/` | User login |
| `/accounts/logout/` | User logout |
| `/accounts/profile/` | User profile |

## 9. Performance Testing Instructions

Run the Django shell:

```bash
python manage.py shell
```

Use Django's `CaptureQueriesContext` to measure database queries and Python's `perf_counter()` to measure execution time.

Compare normal ORM queries with optimized queries using `select_related()` and `prefetch_related()`.

## 10. Project Structure

```text
django_blog_project/
│
├── accounts/
├── blog/
│   ├── templates/
│   │   └── blog/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## 11. Conclusion

The Daily Note demonstrates the implementation of Django caching techniques and database query optimization. Per-view caching, template fragment caching, low-level caching, `select_related()`, and `prefetch_related()` were implemented and tested.

Performance testing demonstrated a reduction in database queries when using `select_related()`. These techniques provide a foundation for building more efficient and scalable Django applications.

## Developer

**Bhavesh Khobre**

GitHub: https://github.com/bhaveshkhobre