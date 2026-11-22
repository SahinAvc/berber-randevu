from django.db import models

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
    is_active = models.BooleanField("Aktif", default=True)

    class Meta:
        verbose_name = "Berber"
        verbose_name_plural = "Berberler"

    def __str__(self):
        return self.name        