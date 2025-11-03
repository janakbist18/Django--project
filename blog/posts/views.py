from django.shortcuts import render
from .models import Post

# Create your views here.
def blog_list(request):  # use underscore, not dash
    posts = Post.objects.all()
    context = {
        "posts": posts
        }
    return render(request, 'blog_list.html', context)


#get single blog
def blog_detail(request, post_id):
    post = Post.objects.get(id= post_id)

    context = {
        'post': post
    }

    return render(request, 'blog_detail.html', context)