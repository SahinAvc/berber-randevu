from django.contrib import admin
from .models import SiteSettings, Service, Barber

admin.site.register(SiteSettings)
admin.site.register(Service)
admin.site.register(Barber)


