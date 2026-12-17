from django.shortcuts import render

from django.shortcuts import render
from .models import Post

def home(request):
    posts = (
        Post.objects
        .filter(is_archived=False)
        .select_related('author')
        .prefetch_related('media')
        .order_by('-created_at')
    )

    return render(request, 'home.html', {'posts': posts})