from datetime import datetime, timedelta

from django.utils import timezone

from shop.models import DayOff, WorkingHours
from .models import Appointment

SLOT_STEP_MINUTES = 30

def get_available_slots(barber, service, day):
    if DayOff.objects.filter(barber=barber, date=day).exists():
        return []

    try:
        hours = WorkingHours.objects.get(barber=barber, weekday=day.weekday())
    except WorkingHours.DoesNotExist:
        return []

    duration = timedelta(minutes=service.duration_minutes) 
    step = timedelta(minutes=SLOT_STEP_MINUTES)

    open_dt = timezone.make_aware(datetime.combine(day, hours.start_time))
    close_dt = timezone.make_aware(datetime.combine(day, hours.end_time))

    busy = list(
        Appointment.objects.filter(barber=barber, start__lt= close_dt, end__gt=open_dt)
        .exclude(status=Appointment.Status.CANCELLED)
    )   

    now = timezone.now()
    slots = []
    current = open_dt
    while current + duration <= close_dt:
        slot_end = current + duration
        overlaps = any(current < a.end and slot_end > a.start for a in busy)
        if current > now and not overlaps:
            slots.append(current)
        current += step
    return slots        