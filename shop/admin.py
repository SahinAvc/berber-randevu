from django.contrib import admin
from .models import SiteSettings, Service, Barber, WorkingHours


class WorkingHoursInline(admin.TabularInline):
    model = WorkingHours
    extra = 7


@admin.register(Barber)
class BarberAdmin(admin.ModelAdmin):
    inlines = [WorkingHoursInline]


admin.site.register(SiteSettings)
admin.site.register(Service)
admin.site.register(WorkingHours)