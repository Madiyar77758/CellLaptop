from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp


def google_login_safe(request):
    try:
        site = Site.objects.get_current()
        SocialApp.objects.get(provider="google", sites=site)
        return redirect("/accounts/google/login/")
    except Exception:
        messages.error(request, "Google-вход не настроен. Добавь SocialApp (Google) и привяжи Site в админке.")
        return redirect("/")


from django.shortcuts import render

# Create your views here.
