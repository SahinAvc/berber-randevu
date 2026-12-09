# Berber Randevu Sistemi

Django ile geliştirilmiş randevu yönetim sistemi. Admin panelinden
renk, logo ve metinler değiştirilerek farklı dükkanlara uyarlanabilir.

## Özellikler
- Boş saat hesabı: çalışma saatleri, izin günleri, hizmet süresi ve mevcut randevulara göre
- Çift rezervasyon koruması (transaction + satır kilidi)
- Roller: müşteri, berber, dükkan sahibi (yetki sunucuda kontrol edilir)
- Berber paneli: yalnızca kendi randevularını görür, onayla / reddet / tamamla
- Misafir randevu: gizli (UUID) link ile görüntüleme ve iptal
- Üyeler için "Randevularım", misafire hesap oluşturma teklifi
- E-posta bildirimleri
- Spam korumalı geri bildirim formu (honeypot)
- `setup_shop` komutu ile tek komutta ilk kurulum

## Ekran görüntüleri

### Ana sayfa


![Ana sayfa - giriş](docs/anasayfa-1.png)


![Ana sayfa - hizmetler](docs/anasayfa-2.png)


![Ana sayfa - hakkımızda](docs/anasayfa-3.png)

### Randevu seçimi

![Randevu sayfası](docs/randevu.png)

## Teknolojiler
Python, Django, SQLite / PostgreSQL, HTML, CSS, JavaScript

## Kurulum
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    copy .env.example .env
    python manage.py migrate
    python manage.py setup_shop
    python manage.py createsuperuser
    python manage.py runserver

## Teknik notlar
- Çakışma kontrolü: yeni aralık [A,B), mevcut [C,D) çakışır <=> A < D ve B > C
- Saat dilimi: veritabanında UTC, ekranda Europe/Istanbul
- Gizli ayarlar `.env` dosyasından okunur

## Lisans
Bu proje portföy amaçlı yayınlanmıştır. Tüm hakları saklıdır.
İzinsiz ticari kullanım, kopyalama ve dağıtım yasaktır.
