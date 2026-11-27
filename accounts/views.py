from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import RegisterForm

from django.core.exceptions import ValidationError

from booking.models import Appointment


def register(request):
    token = request.GET.get("randevu") or request.POST.get("randevu", "")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        if token:
            try:
                Appointment.objects.filter(token=token, customer__isnull=True).update(customer=user)
            except (ValueError, ValidationError):
                pass
        login(request, user)
        return redirect("my_appointments" if token else "home")
    return render(request, "accounts/register.html", {"form": form, "token": token})


@login_required
def after_login(request):
    if request.user.role == "owner":
        return redirect("owner_panel")
    if hasattr(request.user, "barber_profile"):
        return redirect("panel")
    return redirect("home")