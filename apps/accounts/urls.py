from django.urls import path, include
from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.user_login, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.user_logout, name="logout"),
]

# Allauth socialaccount URLs (OAuth callbacks)
urlpatterns += [
    path("__allauth/", include("allauth.urls")),
]
