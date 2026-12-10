# Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

## Öğrenci Bilgileri
- Ad Soyad: Elif Naz Zeybek
- Öğrenci No: 26360859062

## Proje Konusu
3. Proje - Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)
## Kurulum ve Çalıştırma
- Gereken Python sürümü: Python 3.14.7 (Herhangi bir harici kütüphane gerektirmez, Python standart kütüphanesi ile çalışır.)
```
python src/main.py
```

## Proje ve Algoritma Açıklaması
### Genel mantık
Bilgisayar mimarisinde Merkezi İşlem Birimi (CPU) içindeki Aritmetik/Mantık Birimi (ALU), veriler üzerinde yalnızca dört işlem değil, doğrudan bit düzeyinde mantıksal işlemler de gerçekleştirir. Donanım kontrolünde her cihaz için bellekte ayrı bir değişken ayırmak yerine, tek bir 8-bitlik tamsayı (1 bayt) durum yazmacı (Status Register / Flags) gibi kullanılarak bellek tasarrufu sağlanır.   Bu uygulamada 0 ile 255 arasında değer alabilen tek bir değişken (donanim_durumu), ikilik (binary) sistemde sağdan sola (0'dan 7'ye) 8 farklı donanım birimini temsil eder:   


- Bit 0: Güç (Power)
- Bit 1: Wi-Fi
- Bit 2: Bluetooth
- Bit 3: Kamera
- Bit 4: Mikrofon
- Bit 5: GPS
- Bit 6: Hoparlör
- Bit 7: Bildirim LED'i

Program başlangıçta tüm donanımları kapalı kabul ettiği için durumu 0 (00000000) olarak başlatır. İstenen tek bir cihaz üzerinde değişiklik yaparken diğer 7 cihazın mevcut durumunu bozmamak için Bit Maskeleme (Bit Masking) tekniği uygulanır. Önce 1 << bit_indeksi ifadesiyle sadece hedef biti 1 olan bir maske üretilir; ardından açma, kapatma veya tersine çevirme işlemine göre uygun bitwise operatörü (|, &, ~, ^) ile durum baytı güncellenir.   

### Fonksiyonlar
- `durum_goster`: Mevcut onluk (decimal) durum değerini f"{durum:08b}" biçimlendirmesiyle 8 haneli ikilik metne çevirir. Ardından 7'den 0'a kadar her biti (durum >> indeks) & 1 işlemiyle sağa kaydırıp izole eder; bit 1 ise [ X ] AÇIK, 0 ise [   ] KAPALI olarak tablo halinde konsola basar.
- `ozellik_ac`: Bitwise OR (|) ve sola kaydırma (<<) kullanarak ilgili biti 1 yapar (durum | (1 << bit_indeksi)). 0 ile OR işlemine giren diğer bitler eski değerlerini korurken hedef bit kesin olarak 1 yapılır.
- `ozellik_kapat`: Bitwise AND (&) ve NOT (~) maskelemesi kullanarak ilgili biti 0 yapar (durum & ~(1 << bit_indeksi)). Önce hedef biti 1 olan maske oluşturulur, ~ operatörüyle ters çevrilerek hedef bit 0, diğer tüm bitler 1 yapılır ve mevcut durumla AND işlemine sokulur.
- `ozellik_tersine_cevir`: Bitwise XOR (^) kullanarak ilgili bitin mevcut durumunu tersine çevirir (durum ^ (1 << bit_indeksi)). Hedef bit 1 ise 0'a, 0 ise 1'e dönüşür; diğer bitler değişmeden kalır.
- `bit_indeksi_al`: Kullanıcıya bit indekslerinin hangi donanımlara karşılık geldiğini listeler ve 0 ile 7 arasında geçerli bir tam sayı girilene kadar kontrol döngüsü kurarak hatalı girişlerde programın çökmesini engeller.
- `main`: Programın ana yönetim döngüsüdür. Başlangıç durumunu 0 olarak tanımlar, kullanıcıya 4 temel kontrol seçeneğini içeren menüyü sunar ve seçime göre ilgili bit maskeleme fonksiyonunu çağırarak güncel durumu ekrana yazdırır.
