from django.urls import path
from .views import google_login_safe

app_name = "accounts"

urlpatterns = [
    path("login/google/", google_login_safe, name="google_login"),
]
