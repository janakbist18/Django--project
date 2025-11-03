
from django.shortcuts import render
from posts.models import Post

# Create your views here.
def home(request):
    posts = Post.objects.all().order_by('-created_at')[:1]

    context = {
        "posts" : posts
    }
    return render(request, 'home.html')



#about page
def about(request):
    return render(request, 'about.html')