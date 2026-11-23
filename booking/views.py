from datetime import date

from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from shop.models import Barber, Service
from .services import get_available_slots

def slots(request):
    barbers = Barber.objects.filter(is_active=True)
    services = Service.objects.filter(is_active= True)
    available = []
    selected_barber = selected_service = selected_day = None

    barber_id = request.GET.get("barber")
    service_id = request.GET.get("service")
    day_str = request.GET.get("day")

    if barber_id and service_id and day_str:
        selected_barber = get_object_or_404(Barber, id=barber_id, is_active=True)
        selected_service = get_object_or_404(Service, id= service_id, is_active=True)

        try:
            selected_day = date.fromisoformat(day_str)
        except ValueError:
            selected_day = None
        if selected_day and selected_day >= timezone.localdate():
            available = [
                timezone.localtime(s) for s in
                get_available_slots(selected_barber,selected_service,selected_day)        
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