"""Yolculuğun yakıt ihtiyacını ve maliyetini hesaplar."""


class Yolculuk:
    """Tek yolculuğa ait bilgileri bir arada tutar."""

    def __init__(self, mesafe, tuketim, fiyat):
        """Kilometre, 100 km başına litre ve litre fiyatını saklar."""
        self.mesafe = mesafe
        self.tuketim = tuketim
        self.fiyat = fiyat

    def yakit_litre(self):
        """Mesafeye göre gereken litreyi hesaplar."""
        return self.mesafe * self.tuketim / 100

    def toplam_tutar(self):
        """Yol boyunca harcanacak yakıtın tutarını döndürür."""
        return self.yakit_litre() * self.fiyat

    def km_maliyeti(self):
        """Bir kilometrenin yakıt maliyetini döndürür."""
        return self.toplam_tutar() / self.mesafe
