from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from .forms import RegisterForm


def home_view(request):
    return render(request, "usuarios/home.html")


class CustomLoginView(LoginView):
    template_name = "usuarios/login.html"


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "usuarios/register.html", {"form": form})


@login_required
def profile_view(request):
    return render(request, "usuarios/profile.html", {"user": request.user})
