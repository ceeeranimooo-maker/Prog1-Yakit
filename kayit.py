"""Her hesabı önceki sonuçları silmeden kaydeder."""

from pathlib import Path


def kaydet(metin):
    """Sonucu programın yanına ekler ve kayıt durumunu döndürür."""
    dosya = Path(__file__).with_name("gecmis.txt")
    try:
        with dosya.open("a", encoding="utf-8") as gecmis:
            gecmis.write(metin + "\n\n")
        return True
    except OSError:
        return False
