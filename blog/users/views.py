from django.shortcuts import render, redirect
from .form import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate , logout
from django.contrib import messages

# Create your views here.

# register view
def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user= form.save()
            login(request, user)
            messages.success(request,"Welcome, your account has been created.")
        else:
            messages.error(request, "please correct the errors")
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})

#login view

def login_view(request):
     if request.user.is_authenticated:
        return redirect("home")
     if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "login sucessfully.")
            return redirect("home")
        else:
            messages.error(request, "invalid username or password")
     else:
        form = AuthenticationForm()

     return render(request, 'login.html', {'form': form})

#logout view
def logout_view(request):
    logout(request)
    messages.success(request, "you have been logged out sucessfully.")
    return redirect("login")