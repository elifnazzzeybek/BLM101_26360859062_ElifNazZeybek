# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# 3. Grup: Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Sanal Donanım Durum Paneli)

# 8-bitlik durum yazmacındaki (Status Register) her bir bitin temsil ettiği donanımlar
DONANIMLAR = [
    "Güç (Power)",       # 0. Bit (En sağdaki bit - 2^0)
    "Wi-Fi",             # 1. Bit (2^1)
    "Bluetooth",         # 2. Bit (2^2)
    "Kamera",            # 3. Bit (2^3)
    "Mikrofon",          # 4. Bit (2^4)
    "GPS",               # 5. Bit (2^5)
    "Hoparlör",          # 6. Bit (2^6)
    "Bildirim LED'i"     # 7. Bit (En soldaki bit - 2^7)
]


def durum_goster(durum):
    """
    Mevcut 8-bitlik tamsayı durumunu ikilik (binary) formatta ve
    donanım bazında kutucuklu tablo halinde ekrana yazdırır.
    """
    # Sayıyı başında sıfırlar olacak şekilde 8 haneli ikilik metne çevirir (Örn: '00000101')
    ikilik_gorunum = f"{durum:08b}"

    print("\n" + "=" * 54)
    print(f"GÜNCEL DURUM BAYTI : [ {' '.join(ikilik_gorunum)} ]  (Onluk: {durum})")
    print("BİT İNDEKSLERİ     :   7 6 5 4 3 2 1 0")
    print("=" * 54)

    # 7. bitten 0. bite doğru her cihazın açık/kapalı durumunu kontrol et
    for indeks in range(7, -1, -1):
        # İlgili bitin 1 mi 0 mı olduğunu anlamak için sağa kaydırıp 1 ile AND'leriz
        bit_degeri = (durum >> indeks) & 1
        sembol = "[ X ] AÇIK  " if bit_degeri == 1 else "[   ] KAPALI"
        print(f"Bit {indeks} | {DONANIMLAR[indeks]:<16} : {sembol}")

    print("=" * 54)


def ozellik_ac(durum, bit_indeksi):
    """
    Bitwise OR (|) ve sola kaydırma (<<) kullanarak ilgili biti 1 yapar.
    Diğer bitlerin mevcut durumunu korur.
    """
    maske = 1 << bit_indeksi
    yeni_durum = durum | maske
    return yeni_durum


def ozellik_kapat(durum, bit_indeksi):
    """
    Bitwise AND (&) ve NOT (~) maskelemesi kullanarak ilgili biti 0 yapar.
    Önce hedef biti 1 olan maske üretilir, ~ ile ters çevrilerek hedef bit 0 yapılır.
    """
    maske = ~(1 << bit_indeksi)
    yeni_durum = durum & maske
    return yeni_durum


def ozellik_tersine_cevir(durum, bit_indeksi):
    """
    Bitwise XOR (^) kullanarak ilgili bit 1 ise 0, 0 ise 1 yapar (Toggle).
    """
    maske = 1 << bit_indeksi
    yeni_durum = durum ^ maske
    return yeni_durum


def bit_indeksi_al():
    """
    Kullanıcıdan 0 ile 7 arasında geçerli bir donanım bit indeksi alır.
    Hatalı girişlerde programın çökmesini engeller.
    """
    print("\nDonanım Listesi:")
    for i, ad in enumerate(DONANIMLAR):
        print(f"  {i} -> {ad}")

    while True:
        try:
            secim = int(input("İşlem yapılacak donanım numarasını girin (0-7): "))
            if 0 <= secim <= 7:
                return secim
            else:
                print("Hata: Lütfen 0 ile 7 arasında bir sayı girin.")
        except ValueError:
            print("Hata: Geçersiz giriş! Lütfen rakam girin.")


def main():
    """
    Ana program döngüsü. Başlangıçta tüm donanımları kapalı (00000000) kabul eder
    ve kullanıcı menüsünü yönetir.
    """
    # Başlangıç durumu: Tüm bitler 0 (00000000)
    donanim_durumu = 0

    print("Sanal Donanım Durum Paneli Başlatıldı.")
    durum_goster(donanim_durumu)

    while True:
        print("\n--- KONTROL MENÜSÜ ---")
        print("1 - Durumları Gör")
        print("2 - Bir Özelliği Aç (Bitwise OR |)")
        print("3 - Bir Özelliği Kapat (Bitwise AND & ve NOT ~)")
        print("4 - Bir Özelliği Tersine Çevir (Bitwise XOR ^)")
        print("0 - Çıkış")

        secim = input("Seçiminiz (0-4): ").strip()

        if secim == "1":
            durum_goster(donanim_durumu)

        elif secim == "2":
            indeks = bit_indeksi_al()
            donanim_durumu = ozellik_ac(donanim_durumu, indeks)
            print(f"\n>> {DONANIMLAR[indeks]} (Bit {indeks}) AÇILDI.")
            durum_goster(donanim_durumu)

        elif secim == "3":
            indeks = bit_indeksi_al()
            donanim_durumu = ozellik_kapat(donanim_durumu, indeks)
            print(f"\n>> {DONANIMLAR[indeks]} (Bit {indeks}) KAPATILDI.")
            durum_goster(donanim_durumu)

        elif secim == "4":
            indeks = bit_indeksi_al()
            donanim_durumu = ozellik_tersine_cevir(donanim_durumu, indeks)
            print(f"\n>> {DONANIMLAR[indeks]} (Bit {indeks}) TERSİNE ÇEVRİLDİ.")
            durum_goster(donanim_durumu)

        elif secim == "0":
            print("Panel kapatılıyor. İyi çalışmalar!")
            break

        else:
            print("Geçersiz menü seçimi! Lütfen 0 ile 4 arasında bir değer girin.")


# Program doğrudan çalıştırıldığında main() fonksiyonunu başlatır
if __name__ == "__main__":
    main()
