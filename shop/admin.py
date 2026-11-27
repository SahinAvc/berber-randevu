from django.contrib import admin
from .models import SiteSettings, Service, Barber, WorkingHours, DayOff, Testimonial, Feedback


class WorkingHoursInline(admin.TabularInline):
    model = WorkingHours
    extra = 7


class DayOffInline(admin.TabularInline):
    model = DayOff
    extra = 1


@admin.register(Barber)
class BarberAdmin(admin.ModelAdmin):
    inlines = [WorkingHoursInline, DayOffInline]


admin.site.register(SiteSettings)
admin.site.register(Service)

admin.site.register(Testimonial)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("message", "created_at", "is_read")
    list_filter = ("is_read",)