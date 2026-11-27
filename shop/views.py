from django import forms
from django.shortcuts import redirect, render
from django.urls import reverse

from booking.models import Appointment
from .models import Barber, Feedback, Service, Testimonial


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ("message",)


def home(request):
    barbers = Barber.objects.filter(is_active=True)
    stats = {
        "barbers": barbers.count(),
        "customers": Appointment.objects.values("customer_phone").distinct().count(),
        "appointments": Appointment.objects.exclude(status=Appointment.Status.CANCELLED).count(),
    }
    context = {
        "services": Service.objects.filter(is_active=True),
        "barbers": barbers,
        "testimonials": Testimonial.objects.filter(is_active=True),
        "stats": stats,
        "sent": request.GET.get("sent") == "1",
    }
    return render(request, "shop/home.html", context)


def feedback(request):
    if request.method == "POST" and not request.POST.get("website"):
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect(reverse("home") + "?sent=1#geri-bildirim")