from django.shortcuts import render

from .models import Service, Barber, SiteSettings

def home(request):
    context = {
        "settings": SiteSettings.objects.first(),
        "services": Service.objects.filter(is_active=True),
        "barbers": Barber.objects.filter(is_active=True),
    }

    return render(request, "shop/home.html", context)


