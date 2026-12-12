# =============================================================
#  kelime_oyunu.py  —  KELİME TAHMİN OYUNU
# =============================================================
#  Program gizli bir kelime seçer. Oyuncu harf harf tahmin eder.
#  6 yanlış hakkı vardır.
#
#  Burada sadece KELİMELER ve FONKSİYONLAR var.
#  Fonksiyonlar print() yapmaz, sonucu return eder.
# =============================================================

import random

TOPLAM_HAK = 6

# Her kelime bir sözlük: kelimenin kendisi ve bir ipucu
KELIMELER = [
    {"kelime": "bilgisayar", "ipucu": "Programları çalıştıran makine"},
    {"kelime": "klavye", "ipucu": "Üzerinde harf tuşları var"},
    {"kelime": "python", "ipucu": "Bu kursta öğrendiğimiz dil"},
    {"kelime": "kelebek", "ipucu": "Tırtıldan dönüşen renkli böcek"},
    {"kelime": "zürafa", "ipucu": "Boynu en uzun hayvan"},
    {"kelime": "karpuz", "ipucu": "Yazın yenen, içi kırmızı meyve"},
    {"kelime": "şemsiye", "ipucu": "Yağmurda açılır"},
    {"kelime": "penguen", "ipucu": "Uçamayan, buzullarda yaşayan kuş"},
    {"kelime": "uçurtma", "ipucu": "Rüzgârlı günlerde gökyüzünde uçurulur"},
    {"kelime": "astronot", "ipucu": "Uzaya giden kişi"},
]


def kelime_sec():
    """Listeden rastgele bir kelime sözlüğü seçer."""
    return random.choice(KELIMELER)


def gizli_kelime(kelime, tahminler):
    """Bilinen harfleri gösterir, bilinmeyenlerin yerine _ koyar.
    Örnek: kelime='karpuz', tahminler=['a', 'z']  ->  '_ a _ _ _ z'"""
    ekran = []
    for harf in kelime:
        if harf in tahminler:
            ekran.append(harf)
        else:
            ekran.append("_")
    return " ".join(ekran)


def yanlis_harfler(kelime, tahminler):
    """Kelimede OLMAYAN tahminlerin listesi."""
    yanlislar = []
    for harf in tahminler:
        if harf not in kelime:
            yanlislar.append(harf)
    return yanlislar


def kalan_hak(kelime, tahminler):
    """Toplam haktan yanlış sayısını çıkarır."""
    return TOPLAM_HAK - len(yanlis_harfler(kelime, tahminler))


def kazandi_mi(kelime, tahminler):
    """Kelimenin bütün harfleri tahmin edildiyse True."""
    for harf in kelime:
        if harf not in tahminler:
            return False
    return True
