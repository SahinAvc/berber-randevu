1-)Neden özel User modelini projenin başında tanımladık?

 Django'nun hazır User modeline sonradan alan eklemek (telefon, rol gibi) zordur. Çünkü başka tablolar (migration'lar, admin, izinler) ilk migrate'te hazır User'a bağlanır. Sonradan AUTH_USER_MODEL değiştirirsen veritabanı ilişkileri bozulur, kayıtlı veriyi elle taşımak gerekir. Baştan kendi modelimizi tanımlarsak maliyeti sıfır, ihtiyaç olunca alan ekleriz.


2-)INSTALLED_APPS'e app eklemezsek ne olur?

INSTALLED_APPS'e eklenmeyen app'in modelleri Django tarafından tanınmaz. Yani makemigrations o app için migration üretmez, tablo oluşmaz, admin panelinde görünmez. Ayrıca app içindeki admin.py ve şablonlar da yüklenmez.

3-)blank=True ile null=True arasındaki fark nedir?

null=True: Veritabanı seviyesinde. Sütunda NULL (değer yok) saklanabilir.
blank=True: Doğrulama seviyesinde. Form veya admin alanı boş bırakmaya izin verir, veritabanına dokunmaz.