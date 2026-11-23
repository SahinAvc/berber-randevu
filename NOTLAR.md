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