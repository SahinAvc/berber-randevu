from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("geri-bildirim/", views.feedback, name="feedback"),
]