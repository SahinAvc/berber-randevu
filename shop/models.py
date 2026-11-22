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


