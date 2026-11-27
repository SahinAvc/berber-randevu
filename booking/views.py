from datetime import date, datetime
from .notifications import notify_new_appointment, notify_status_change

from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from shop.models import Barber, Service
from .forms import BookingForm
from .models import Appointment
from .services import get_available_slots

from django.contrib.auth.decorators import login_required
from django.contrib import messages

from functools import wraps


def slots(request):
    barbers = Barber.objects.filter(is_active=True)
    services = Service.objects.filter(is_active=True)
    available = []
    selected_barber = selected_service = selected_day = None

    barber_id = request.GET.get("barber")
    service_id = request.GET.get("service")
    day_str = request.GET.get("day")

    if barber_id and service_id and day_str:
        selected_barber = get_object_or_404(Barber, id=barber_id, is_active=True)
        selected_service = get_object_or_404(Service, id=service_id, is_active=True)

        try:
            selected_day = date.fromisoformat(day_str)
        except ValueError:
            selected_day = None

        if selected_day and selected_day >= timezone.localdate():
            available = [
                timezone.localtime(s)
                for s in get_available_slots(selected_barber, selected_service, selected_day)
            ]

    context = {
        "barbers": barbers,
        "services": services,
        "available": available,
        "selected_barber": selected_barber,
        "selected_service": selected_service,
        "selected_day": selected_day,
    }
    return render(request, "booking/slots.html", context)


def book(request):
    data = request.POST if request.method == "POST" else request.GET
    try:
        barber = get_object_or_404(Barber, id=data.get("barber"), is_active=True)
        service = get_object_or_404(Service, id=data.get("service"), is_active=True)
        start = timezone.make_aware(datetime.fromisoformat(data.get("start", "")))
    except (ValueError, TypeError):
        raise Http404

    initial = {}
    if request.user.is_authenticated:
        initial = {
            "customer_name": request.user.get_full_name() or request.user.username,
            "customer_phone": request.user.phone,
            "customer_email": request.user.email,
        }
    form = BookingForm(request.POST or None, initial=initial)

    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            Barber.objects.select_for_update().get(id=barber.id)
            free = get_available_slots(barber, service, timezone.localtime(start).date())
            if start in free:
                appointment = Appointment.objects.create(
                    customer=request.user if request.user.is_authenticated else None,
                    barber=barber,
                    service=service,
                    customer_name=form.cleaned_data["customer_name"],
                    customer_phone=form.cleaned_data["customer_phone"],
                    customer_email=form.cleaned_data["customer_email"],
                    start=start,
                )
                notify_new_appointment(appointment)
                return redirect("manage", token=appointment.token)
            form.add_error(None, "Bu saat az önce doldu, lütfen başka bir saat seçin.")

    context = {"form": form, "barber": barber, "service": service, "start": start}
    return render(request, "booking/book.html", context)


def done(request):
    return render(request, "booking/done.html")


def manage(request, token):
    appointment = get_object_or_404(Appointment, token=token)
    can_cancel = (
        appointment.status in (Appointment.Status.PENDING, Appointment.Status.CONFIRMED)
        and appointment.start > timezone.now()
    )
    if request.method == "POST" and can_cancel:
        appointment.status = Appointment.Status.CANCELLED
        appointment.save()
        return redirect("manage", token=token)
    show_signup = not request.user.is_authenticated and appointment.customer is None
    return render(
        request,
        "booking/manage.html",
        {"appointment": appointment, "can_cancel": can_cancel, "show_signup": show_signup},
    )

def owner_required(view):
    @wraps(view)
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.role != "owner":
            raise Http404
        return view(request, *args, **kwargs)
    return wrapper

@owner_required
def owner_panel(request):
    appointments = Appointment.objects.select_related("barber", "service").exclude(
        status=Appointment.Status.CANCELLED
    )

    barber_id = request.GET.get("barber")
    day_str = request.GET.get("day")

    if barber_id and barber_id.isdigit():
        appointments = appointments.filter(barber_id=int(barber_id))
    if day_str:
        try:
            appointments = appointments.filter(start__date=date.fromisoformat(day_str))
        except ValueError:
            pass
    else:
        appointments = appointments.filter(start__gte=timezone.now())

    context = {
        "appointments": appointments,
        "barbers": Barber.objects.all(),
        "selected_barber": barber_id,
        "selected_day": day_str or "",
    }
    return render(request, "booking/owner_panel.html", context)


@owner_required
def owner_action(request, pk, action):
    if request.method != "POST":
        raise Http404
    appointment = get_object_or_404(Appointment, pk=pk)
    transitions = {
        "confirm": (Appointment.Status.PENDING, Appointment.Status.CONFIRMED),
        "reject": (Appointment.Status.PENDING, Appointment.Status.CANCELLED),
        "complete": (Appointment.Status.CONFIRMED, Appointment.Status.COMPLETED),
    }
    if action not in transitions:
        raise Http404
    required, new_status = transitions[action]
    if appointment.status == required:
        appointment.status = new_status
        appointment.save()
    return redirect("owner_panel")

def get_barber_or_404(user):
    barber = getattr(user, "barber_profile", None)
    if barber is None:
        raise Http404
    return barber


@login_required
def panel(request):
    barber = get_barber_or_404(request.user)
    appointments = (
        Appointment.objects.filter(barber=barber, start__gte=timezone.now())
        .exclude(status=Appointment.Status.CANCELLED)
        .select_related("service")
    )
    return render(request, "booking/panel.html", {"barber": barber, "appointments": appointments})


@login_required
def panel_action(request, pk, action):
    if request.method != "POST":
        raise Http404
    barber = get_barber_or_404(request.user)
    appointment = get_object_or_404(Appointment, pk=pk, barber=barber)

    transitions = {
        "confirm": (Appointment.Status.PENDING, Appointment.Status.CONFIRMED),
        "reject": (Appointment.Status.PENDING, Appointment.Status.CANCELLED),
        "complete": (Appointment.Status.CONFIRMED, Appointment.Status.COMPLETED),
    }
    if action not in transitions:
        raise Http404
    required, new_status = transitions[action]
    if appointment.status == required:
        appointment.status = new_status
        appointment.save()
        notify_status_change(appointment)
    return redirect("panel")


@login_required
def my_appointments(request):
    appointments = (
        Appointment.objects.filter(customer=request.user)
        .select_related("barber", "service")
        .order_by("-start")
    )
    return render(request, "booking/my_appointments.html", {"appointments": appointments})