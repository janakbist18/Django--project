from django.shortcuts import render

# Create your views here.
def dashboard_main(request):
    return render(request, 'main.html')

#category list
def list_category(request):
    return render(request, 'category/category_list.html')

# add category form
def add_category(request):
    return render(request, 'category/category_Form.html')

#add category form
def update_category(request, cat_id):
    return render(request, 'category/category_Form.html')

#delete category form
def delete_category(request, cat_id):
   pass

#post list
def list_post(request):
    return render(request, 'post/post_list.html')

# add post form
def add_post(request):
    return render(request, 'post/post_Form.html')

#update post form
def update_post(request, post_id):
    return render(request, 'post/post_Form.html')

#delete post form
def delete_post(request, post_id):
   pass