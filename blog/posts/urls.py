from django.urls import path
from .views import blog_detail, blog_list

urlpatterns = [
    path("blogs/", blog_list, name="blog_list"),
    path("blog/<int:post_id>/", blog_detail, name="blog_detail")
]
