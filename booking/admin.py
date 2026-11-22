from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("customer_name","barber","service","start","status")
    list_filter = ("status", "barber")
    search_fields = ("customer_name", "customer_phone")
    readonly_fields = ("end",)