
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.views.decorators.cache import cache_page
from django.core.cache import cache

from .models import Post, Comment
from .forms import PostForm, CommentForm


@cache_page(60 * 5)
def post_list(request):
    page_number = request.GET.get('page', '1')
    cache_key = f'homepage_posts_page_{page_number}'

    posts_data = cache.get(cache_key)

    if posts_data is None:
        post_queryset = Post.objects.all()

        paginator = Paginator(post_queryset, 6)
        posts_page = paginator.get_page(page_number)

        posts_data = {
            'post_ids': list(
                posts_page.object_list.values_list('id', flat=True)
            ),
            'number': posts_page.number,
            'num_pages': paginator.num_pages,
            'total_posts': paginator.count,
        }

        cache.set(cache_key, posts_data, 300)

    # Retrieve only the posts whose IDs are cached
    posts = Post.objects.filter(
        id__in=posts_data['post_ids']
    ).order_by('-published_at')

    # Reconstruct pagination information
    paginator = Paginator([], 6)
    posts_page = paginator.page(1)
    posts_page.object_list = posts
    posts_page.number = posts_data['number']
    posts_page.paginator = paginator

    # Keep pagination metadata from the cached result
    posts_page.paginator.count = posts_data['total_posts']
    posts_page.paginator.num_pages = posts_data['num_pages']

    return render(request, 'blog/post_list.html', {
        'posts': posts_page,
    })


def post_detail(request, pk):
    post = get_object_or_404(
        Post.objects.prefetch_related('comments'),
        pk=pk
    )

    if request.method == 'POST':
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()

            messages.success(
                request,
                'Your comment has been published.'
            )
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'form': form,
        'comments': post.comments.all(),
    })

def optimized_comments(request):
    comments = Comment.objects.select_related('post').all()

    return render(request, 'blog/optimized_comments.html', {
        'comments': comments,
    })


def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save()
            cache.clear()

            messages.success(
                request,
                'Your post has been published.'
            )
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {
        'form': form,
    })
