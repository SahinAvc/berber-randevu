from django.db import models
from django.conf import settings

class SiteSettings(models.Model):
    shop_name = models.CharField("Dükkanın Adı", max_length=100)
    phone = models.CharField("Telefon", max_length=20)
    address = models.TextField("Adres")
    about = models.TextField("Hakkımızda",blank=True)
    logo = models.ImageField("Logo", upload_to="logo/", blank=True)
    primary_color = models.CharField("Ana renk", max_length=7, default="#c8a45c")

    class Meta:
        verbose_name = "Site Ayarı"
        verbose_name_plural = "Site Ayarları"

    def __str__(self):
        return self.shop_name  
      
class Service(models.Model):
    name = models.CharField("Hizmet Adı", max_length=100)
    description = models.TextField("Açıklama", blank=True,)
    duration_minutes = models.PositiveBigIntegerField("Süre (dakika)", default=30)
    price = models.DecimalField("Fiyat", max_digits=8, decimal_places=2)
    is_active = models.BooleanField("aktif", default=True)

    class Meta:
        verbose_name = "Hizmet"
        verbose_name_plural = "Hizmetler"


    def __str__(self):
        return self.name    

class Barber(models.Model):
    name = models.CharField("Ad Soyad", max_length=100)
    photo = models.ImageField("Fotoğraf", upload_to="barbers/", blank=True)
    services = models.ManyToManyField(Service, verbose_name="Verdiği hizmetler", blank=True, related_name="barbers")
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="barber_profile",
        verbose_name="Giriş Hesabı",
    )
    is_active = models.BooleanField("Aktif", default=True)

    class Meta:
        verbose_name = "Berber"
        verbose_name_plural = "Berberler"

    def __str__(self):
        return self.name  

class WorkingHours(models.Model):
    class Weekday(models.IntegerChoices):
        MONDAY = 0, "Pazartesi"
        TUESDAY = 1, "Salı"
        WEDNESDAY = 2, "Çarşamba"
        THURSDAY = 3, "Perşembe"
        FRIDAY = 4, "Cuma"
        SATURDAY = 5, "Cumartesi"
        SUNDAY = 6, "Pazar"

    barber = models.ForeignKey(Barber, on_delete=models.CASCADE, related_name="working_hours", verbose_name="Berber")
    weekday = models.PositiveSmallIntegerField("Gün", choices= Weekday.choices)
    start_time = models.TimeField("Açılış")
    end_time = models.TimeField("Kapanış")

    class Meta:
        verbose_name = "Çalışma Saati"
        verbose_name_plural = "Çalışma saatleri"
        unique_together = ("barber", "weekday")
        ordering = ["barber", "weekday"]

    def __str__(self):
        return f"{self.barber} - {self.get_weekday_display()} {self.start_time:%H:%M}-{self.end_time:%H:%M}"

class DayOff(models.Model):
    barber = models.ForeignKey(Barber, on_delete=models.CASCADE, related_name="days_off", verbose_name="Berber")
    date = models.DateField("Tarih")
    reason = models.CharField("Sebep", max_length=200, blank=True)

    class Meta:
        verbose_name = "İzin Günü"
        verbose_name_plural = "İzin Günleri"
        unique_together = ("barber", "date")
        ordering = ["date"]

    def __str__(self):
        return f"{self.barber}- {self.date:%d.%m.%Y}"         
        








