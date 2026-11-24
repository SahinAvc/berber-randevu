from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import RegisterForm


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")
    return render(request, "accounts/register.html", {"form": form})


@login_required
def after_login(request):
    if request.user.role == "owner":
        return redirect("owner_panel")
    if hasattr(request.user, "barber_profile"):
        return redirect("panel")
    return redirect("home")