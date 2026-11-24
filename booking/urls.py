from django.urls import path

from . import views

urlpatterns = [
    path("randevu/", views.slots, name="slots"),
    path("randevu/al/", views.book, name="book"),
    path("randevu/<uuid:token>/", views.manage, name="manage"),
    path("panel/", views.panel, name="panel"),
    path("panel/<int:pk>/<str:action>/", views.panel_action, name="panel_action"),
]