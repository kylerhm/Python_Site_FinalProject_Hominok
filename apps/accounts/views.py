from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm


def register(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect("ads:home")

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            raw_password = form.cleaned_data["password1"]
            user = authenticate(username=user.username, password=raw_password)
            login(request, user)
            messages.success(request, "Регистрация прошла успешно!")
            return redirect("ads:home")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


def user_login(request):
    """User login view with traditional form and Yandex OAuth."""
    if request.user.is_authenticated:
        return redirect("ads:home")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f"Добро пожаловать, {user.username}!")
            return redirect("ads:home")
        else:
            messages.error(request, "Неверное имя пользователя или пароль.")
    
    return render(request, "accounts/login.html")


@login_required
def user_logout(request):
    """User logout view."""
    logout(request)
    messages.info(request, "Вы вышли из системы.")
    return redirect("ads:home")
