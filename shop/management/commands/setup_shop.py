from datetime import time

from django.core.management.base import BaseCommand

from shop.models import Barber, Service, SiteSettings, WorkingHours


class Command(BaseCommand):
    help = "Yeni bir dükkan için başlangıç verilerini oluşturur."

    def handle(self, *args, **options):
        if SiteSettings.objects.exists():
            self.stdout.write(self.style.WARNING("Site ayarı zaten var, atlandı."))
        else:
            SiteSettings.objects.create(
                shop_name="Dükkan Adı",
                phone="05000000000",
                address="Adres buraya gelecek",
                tagline="Tarzını burada bul.",
            )
            self.stdout.write(self.style.SUCCESS("Site ayarı oluşturuldu."))

        examples = [
            ("Saç kesimi", 30, 250),
            ("Sakal tıraşı", 20, 150),
            ("Saç + sakal", 45, 350),
        ]
        for name, minutes, price in examples:
            _, created = Service.objects.get_or_create(
                name=name,
                defaults={"duration_minutes": minutes, "price": price},
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Hizmet eklendi: {name}"))

        for barber in Barber.objects.all():
            for weekday in range(6):  # Pazartesi-Cumartesi
                WorkingHours.objects.get_or_create(
                    barber=barber,
                    weekday=weekday,
                    defaults={"start_time": time(9, 0), "end_time": time(19, 0)},
                )
        self.stdout.write(self.style.SUCCESS("Kurulum tamam."))