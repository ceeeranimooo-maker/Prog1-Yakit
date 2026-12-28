"""Kullanıcıdan yol bilgilerini alır ve sonuçları gösterir."""

from kayit import kaydet
from yolculuk import Yolculuk


def sayi_al(soru):
    """Virgül veya nokta ile yazılan pozitif bir sayı ister."""
    while True:
        try:
            sayi = float(input(soru).replace(",", "."))
            if 0 < sayi <= 1000000:
                return sayi
        except ValueError:
            print("Sayı okunamadı.")
        print("Sıfırdan büyük, en fazla 1000000 olan bir sayı girin.")


def sonuc_yazisi(yol):
    """Ekran ve dosya için aynı özeti hazırlar."""
    metin = (
        f"{yol.mesafe:g} km | {yol.tuketim:g} L/100 km | "
        f"{yol.fiyat:g} TL/L\n"
        f"Gereken yakıt: {yol.yakit_litre():.2f} L\n"
        f"Toplam maliyet: {yol.toplam_tutar():.2f} TL\n"
        f"Kilometre maliyeti: {yol.km_maliyeti():.2f} TL/km"
    )
    return metin.replace(".", ",")


def main():
    """Bir yolculuğu hesaplar ve geçmişe kaydetmeyi dener."""
    print("ARAÇ YAKIT MALİYETİ")
    mesafe = sayi_al("Toplam mesafe (km): ")
    tuketim = sayi_al("Ortalama tüketim (L/100 km): ")
    fiyat = sayi_al("Yakıt fiyatı (TL/L): ")
    yol = Yolculuk(mesafe, tuketim, fiyat)
    sonuc = sonuc_yazisi(yol)
    print(sonuc)
    if kaydet(sonuc):
        print("Sonuç gecmis.txt dosyasına eklendi.")
    else:
        print("Dosyaya yazılamadı. Klasör izinlerini kontrol edin.")


if __name__ == "__main__":
    main()
