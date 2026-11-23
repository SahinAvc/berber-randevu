1-)Neden özel User modelini projenin başında tanımladık?

 Django'nun hazır User modeline sonradan alan eklemek (telefon, rol gibi) zordur. Çünkü başka tablolar (migration'lar, admin, izinler) ilk migrate'te hazır User'a bağlanır. Sonradan AUTH_USER_MODEL değiştirirsen veritabanı ilişkileri bozulur, kayıtlı veriyi elle taşımak gerekir. Baştan kendi modelimizi tanımlarsak maliyeti sıfır, ihtiyaç olunca alan ekleriz.


2-)INSTALLED_APPS'e app eklemezsek ne olur?

INSTALLED_APPS'e eklenmeyen app'in modelleri Django tarafından tanınmaz. Yani makemigrations o app için migration üretmez, tablo oluşmaz, admin panelinde görünmez. Ayrıca app içindeki admin.py ve şablonlar da yüklenmez.

3-)blank=True ile null=True arasındaki fark nedir?

null=True: Veritabanı seviyesinde. Sütunda NULL (değer yok) saklanabilir.
blank=True: Doğrulama seviyesinde. Form veya admin alanı boş bırakmaya izin verir, veritabanına dokunmaz.

4-)Hizmeti silmek yerine neden is_active=False yapıyoruz

-Randevular bir hizmete bağlı olacak. Hizmeti silersek geçmiş randevular ya silinir (CASCADE) ya da veri bozulur. Pasife alırsak geçmiş kayıtlar ve raporlar (örn. "geçen ay kaç saç kesimi yapıldı") bozulmaz, sadece yeni randevu ekranında hizmet görünmez. Bu yönteme soft delete denir.

-ForeignKey (bire-çok): Bir kayıt tek bir kayda bağlanır. Ürün tek kategoriye aittir. Bağlantı, bağlanan tabloda bir sütun olarak tutulur.
ManyToMany (çoktan-çoğa): İki taraf da birden çok kayda bağlanabilir. Berber birçok hizmet verir, hizmeti birçok berber verir. Django araya ara tablo açar, bağlantılar orada tutulur.

5-)unique_together ne işe yaradı?

-unique_together, aynı alan kombinasyonunun iki kez kaydedilmesini engeller. Burada bir berbere aynı güne iki izin kaydı girilemez. Hem form hem veritabanı seviyesinde çalışır.

6-)Neden request.GET verisini doğrudan kullanmayıp get_object_or_404 ve try/except ile kontrol ediyoruz?

-Neden doğrulama? Adres çubuğundaki ?barber=9999&day=abc gibi veriyi kullanıcı değiştirebilir. Gelen veriye asla güvenmeyiz.
get_object_or_404: Kayıt yoksa (ya da pasifse) sunucu hatası (500) yerine "bulunamadı" (404) döner.
try/except: Hata çıkabilecek kodu dener, hata çıkarsa program çökmek yerine except bloğundaki planı uygular. Burada bozuk tarih yazısı ValueError verir, biz yakalayıp "tarih seçilmedi" sayıyoruz.

7)
İptal linkinde neden sıralı id yerine UUID kullandık?
İptal neden GET değil POST?
default=uuid.uuid4 neden parantezsiz?
Bugün aldığın hatalar ve çözümleri: TypeError ... 'year', no such column ... token (migration), IndentationError, TemplateDoesNotExist, </uuid:token> yazım hatası. "Karşılaştığın bir hatayı anlat" sorusuna bunlar hazır cevap.

-# NOTLAR

# NOTLAR

## Aşama 0: Kurulum
**Neden özel User modeli tanımladık?**
Django'nun hazır User modeline sonradan alan eklemek (telefon, rol) zordur,
çünkü diğer tablolar ilk migrate'te ona bağlanır. AUTH_USER_MODEL'i sonradan
değiştirmek veritabanı ilişkilerini bozar. Baştan kendi modelimizi tanımlarsak
maliyeti sıfırdır. Bu yüzden ilk migrate'ten ÖNCE yapılır.

**INSTALLED_APPS'e app eklemezsek ne olur?**
Django o app'in modellerini, admin kaydını, migration'larını ve şablonlarını
görmez. makemigrations migration üretmez, tablo oluşmaz, admin'de görünmez.
Listedeki bir yazım hatası (virgül unutmak: "booking" "django..." birleşir)
projeyi hiç başlatmaz.

**.gitignore'da neden .env ve db.sqlite3 var?**
.env şifre ve gizli anahtar içerir, internete çıkmamalı. db.sqlite3 gerçek
müşteri verisi içerebilir. venv ise çok büyüktür ve requirements.txt'ten
yeniden kurulabilir.

**requirements.txt ve commit neden?**
requirements.txt bağımlılıkları sürümleriyle kaydeder, proje başka ortamda
tek komutla kurulur. Commit çalışan halin kaydıdır: geri dönüş, tarihçe ve
sürüm takibi sağlar.

## Aşama 1: Modeller
**blank=True ile null=True farkı?**
null=True veritabanı seviyesindedir (sütunda NULL saklanabilir). blank=True
doğrulama seviyesindedir (form/admin alanı boş bırakmaya izin verir).
Metin alanlarında sadece blank=True kullanılır, çünkü boşluğun iki hali
(NULL ve "") karışıklık yaratır. Tarih, sayı ve ForeignKey'de boş kalacaksa
null=True, blank=True birlikte yazılır.

**Hizmeti silmek yerine neden is_active=False?**
Randevular hizmete bağlıdır. Silersek geçmiş kayıtlar ve raporlar bozulur.
Pasife almak (soft delete) geçmişi korur, sadece yeni randevuda görünmez.

**ManyToMany ile ForeignKey farkı?**
ForeignKey bire-çoktur: ürün tek kategoriye aittir, bağlantı sütunu bağlanan
tabloda durur. ManyToMany çoktan-çoğadır: berber çok hizmet verir, hizmeti
çok berber verir. Django araya ara tablo açar.

**unique_together ne işe yarar, olmasaydı ne olurdu?**
Alan kombinasyonunun tekrarını engeller. Burada bir berber için aynı güne iki
çalışma saati (veya aynı tarihe iki izin) girilemez. Olmasaydı çakışan
kayıtlar oluşur, slot hesabı belirsizleşirdi. Hem form hem veritabanı
seviyesinde çalışır.

**unique_together'a neden Barber değil barber yazdık?**
Meta içine model sınıfı değil ALAN adı yazılır. Python büyük/küçük harfe
duyarlıdır. Sınıf adı sadece ForeignKey(Barber, ...) gibi ilişki kurarken
kullanılır.

**Aynı modeli iki kere register edersek?**
Django AlreadyRegistered hatası verir ve sunucu açılmaz. Bir model için tek
bir admin ekranı olabilir. Sessizce birini ezmek yerine baştan uyarır.

## Aşama 3: Randevu ve slot
**Neden hem start hem end saklıyoruz?**
Hizmet süresi sonradan değişse bile eski randevunun saati bozulmaz. Ayrıca
çakışma sorgusu (start < yeni_bitiş ve end > yeni_başlangıç) çok kolay yazılır.

**Bitişi neden save() içinde hesaplıyoruz?**
Elle girmek insan hatasına açıktır. Tek yerde (end = start + süre) hesaplanınca
tutarlılık sağlanır.

**PROTECT ile CASCADE farkı, burada neden PROTECT?**
CASCADE: ana kayıt silinince bağlı kayıtlar da silinir. PROTECT: bağlı kaydı
olan ana kaydın silinmesini engeller. Randevusu olan berber/hizmet silinemez,
geçmiş kayıtlar kaybolmaz.

**Çakışma formülü A < D and B > C neden doğru?**
Yeni aralık [A,B), mevcut [C,D). Çakışmama iki durumdur: yeni olan tamamen
önce biter (B <= C) ya da tamamen sonra başlar (A >= D). Bunların tersi
çakışmadır. < ve > kullandığımız için 13:00-14:00 ile 14:00-15:00
çakışmaz, ardışık randevu mümkündür.

**make_aware neden gerekli?**
Saat dilimi bilgisi olmayan (naive) saati TIME_ZONE (İstanbul) ile aware
yapar. Veritabanındaki randevular aware olduğu için karşılaştırma doğru
çalışır. Yapmazsak saatler kayabilir ve uyarı çıkar.

**Kapalı günü neden hata yerine boş liste yaptık?**
Kapalı gün bir hata değil, normal bir durumdur. Kayıt yoksa o gün kapalı
sayılır, fonksiyon boş liste döner ve arayüz "boş saat yok" der.

## Aşama 4: Müşteri akışı
**URL → view → template nasıl işler?**
Tarayıcı adrese gider, Django urls.py'de eşleşen path'i bulur, ona bağlı view
çalışır, view veriyi veritabanından alıp context olarak template'e verir,
render edilen HTML tarayıcıya döner.

**request.GET'i neden get_object_or_404 ve try/except ile kontrol ediyoruz?**
Adres çubuğundaki veriyi kullanıcı değiştirebilir, gelen veriye güvenilmez.
get_object_or_404 kayıt yoksa 500 yerine 404 döner. try/except bozuk veride
(ör. geçersiz tarih ValueError verir) sitenin çökmesini önler.

**book view'ında neden tekrar start in free kontrolü?**
Arayüze güvenilmez, biri adrese uydurma saat yazabilir. Doğrulama her zaman
sunucuda yapılır.

**transaction.atomic ve select_for_update olmasaydı?**
İki kişi aynı anda aynı saati seçince ikisi de "boş" görüp kaydedebilir,
çift rezervasyon (race condition) oluşurdu. atomic işlemleri bütün yapar,
select_for_update satırı kilitleyip ikinci isteği bekletir. (SQLite'ta etkisiz,
PostgreSQL'de gerçekten kilitler.)

**{% csrf_token %} ne işe yarar?**
Başka bir sitenin kullanıcı adına sahte POST göndermesini (CSRF) engeller.
Her formda gizli, tahmin edilemez bir kod bulunur. Yoksa Django 403 verir.

**İptal linkinde neden UUID?**
Sıralı id (/randevu/5/) ile 6, 7 diye deneyip başkasının randevusunu görüp
iptal etmek mümkün olurdu. UUID tahmin edilemez.

**İptal neden GET değil POST?**
Veriyi değiştiren işlem GET ile yapılmaz. Mesaj uygulamaları ve tarayıcılar
linkleri önizleme için açabilir, GET olsaydı önizleme randevuyu iptal ederdi.
Ayrıca iptal kontrolü (can_cancel) sunucuda yapılır.

**default=uuid.uuid4 neden parantezsiz?**
Fonksiyonu burada çağırmıyoruz, Django her yeni kayıtta kendisi çağırır.
Parantez koyarsak tüm kayıtlar aynı değeri alırdı.

**Unique alan eklerken migration sorusu (Callable default on unique field)?**
Mevcut satırlara aynı default atanınca unique bozulur. Geliştirmede tabloyu
boşaltmak yeterli. Canlıda üç adım: önce null=True ekle, her satıra benzersiz
değer doldur, sonra unique=True yap.

## Karşılaştığım hatalar ve çözümleri
- ModuleNotFoundError 'bookingdjango': INSTALLED_APPS'te virgül eksikti,
  iki string birleşmişti.
- unique_together 'Barber' hatası: alan adı küçük harfle yazılmalıydı.
- NameError DayOffInline: sınıf, kullanıldığı yerden önce tanımlanmalı.
- admin.E034 readonly_fields: ("end") tuple değil string, ("end",) olmalı.
- OperationalError no such column token: modeli değiştirdim ama
  makemigrations/migrate çalıştırmamıştım.
- IndentationError: return satırı girintisizdi, Python blokları girintiyle
  belirler.
- </uuid:token> URL yazım hatası: doğrusu <uuid:token>.
- TemplateDoesNotExist: manage.html dosyasını oluşturmamıştım.
- TypeError 'year' (book view): BURAYA KENDİ YAPTIĞIN DÜZELTMEYİ YAZ.
- django-admin.exe engellendi (Uygulama Denetimi): python -m django ile çalıştırdım.