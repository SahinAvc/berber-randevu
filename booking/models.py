import uuid
from datetime import timedelta

from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models

from shop.models import Barber, Service

phone_validator = RegexValidator(
    regex=r"^05\d{9}$",
    message="Telefon 11 haneli olmalı ve 05 ile başlamalı. Örnek: 05551234567",
)


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Beklemede"
        CONFIRMED = "confirmed", "Onaylandı"
        CANCELLED = "cancelled", "İptal"
        COMPLETED = "completed", "Tamamlandı"

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="appointments",
        verbose_name="Müşteri hesabı",
    )
    barber = models.ForeignKey(Barber, on_delete=models.PROTECT, related_name="appointments", verbose_name="Berber")
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name="appointments", verbose_name="Hizmet")
    customer_name = models.CharField("Müşteri adı", max_length=100)
    customer_phone = models.CharField("Telefon", max_length=11, validators=[phone_validator])
    customer_email = models.EmailField("E-posta", blank=True)
    start = models.DateTimeField("Başlangıç")
    end = models.DateTimeField("Bitiş", blank=True)
    status = models.CharField("Durum", max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField("Oluşturulma", auto_now_add=True)
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    class Meta:
        verbose_name = "Randevu"
        verbose_name_plural = "Randevular"
        ordering = ["start"]

    def save(self, *args, **kwargs):
        if self.start and self.service_id:
            self.end = self.start + timedelta(minutes=self.service.duration_minutes)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer_name} - {self.barber} - {self.start:%d.%m.%Y %H:%M}"