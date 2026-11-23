from django.urls import path

from . import views

urlpatterns = [
    path("randevu/", views.slots, name="slots"),
]