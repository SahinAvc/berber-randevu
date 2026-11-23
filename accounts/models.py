from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = "customer", "Müşteri"
        BARBER = "barber", "Berber"
        OWNER = "owner", "Dükkan Sahibi"

    role = models.CharField("Rol", max_length=100,choices=Role.choices, default=Role.CUSTOMER)
    phone = models.CharField("Telefon", max_length=11, blank=True)    