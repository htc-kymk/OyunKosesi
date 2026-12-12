# =============================================================
#  terminal.py  —  OYUNLARI TERMİNALDE OYNAMAK
# =============================================================
#  Çalıştırmak için (backend klasöründe):   python3 terminal.py
#
#  Bu dosya kullanıcıyla konuşur: input() ile sorar, print() ile yazar.
#  Asıl işi yarisma.py ve kelime_oyunu.py'deki fonksiyonlar yapar.
# =============================================================

import yarisma
import kelime_oyunu


def bilgi_yarismasi_oyna():
    print("\n=== PYTHON BİLGİ YARIŞMASI ===")
    dogru_sayisi = 0
    yanlis_sorular = []

    for soru in yarisma.SORULAR:
        print()
        print(f"[{soru['konu']}]  {soru['soru']}")

        # Sorunun kodu varsa, girintili olarak yazdır
        if soru["kod"] != "":
            print()
            for satir in soru["kod"].split("\n"):
                print("    " + satir)
            print()

        # Şıkları 1, 2, 3, 4 diye numaralandırarak yazdır
        numara = 1
        for sik in soru["siklar"]:
            print(f"  {numara}) {sik}")
            numara = numara + 1

        secim = input("Cevabın (1-4): ")

        # Kullanıcı 1-4 dışında bir şey yazarsa tekrar sor
        while secim not in ["1", "2", "3", "4"]:
            secim = input("Lütfen 1, 2, 3 veya 4 yaz: ")

        secilen = soru["siklar"][int(secim) - 1]   # kullanıcı 1'den, Python 0'dan sayar

        if yarisma.cevap_dogru_mu(soru, secilen):
            print("✅ Doğru!")
            dogru_sayisi = dogru_sayisi + 1
        else:
            print("❌ Yanlış! Doğru cevap:", soru["cevap"])
            yanlis_sorular.append(soru)

    soru_sayisi = len(yarisma.SORULAR)
    print()
    print(f"{soru_sayisi} sorudan {dogru_sayisi} tanesini bildin.")
    print("Puanın:", yarisma.puan_hesapla(dogru_sayisi))
    print(yarisma.sonuc_mesaji(dogru_sayisi, soru_sayisi))

    konular = yarisma.tekrar_edilecek_konular(yanlis_sorular)
    if len(konular) > 0:
        print("Tekrar etmen gereken konular:")
        for konu in konular:
            print("  -", konu)


def kelime_tahmin_oyna():
    print("\n=== KELİME TAHMİN ===")
    secilen = kelime_oyunu.kelime_sec()
    kelime = secilen["kelime"]
    tahminler = []

    print("İpucu:", secilen["ipucu"])

    while True:
        print()
        print(kelime_oyunu.gizli_kelime(kelime, tahminler))
        print("Kalan hak:", kelime_oyunu.kalan_hak(kelime, tahminler))
        print("Yanlış harfler:", kelime_oyunu.yanlis_harfler(kelime, tahminler))

        if kelime_oyunu.kazandi_mi(kelime, tahminler):
            print("🎉 Tebrikler, kelimeyi buldun!")
            break

        if kelime_oyunu.kalan_hak(kelime, tahminler) == 0:
            print("😢 Hakkın bitti. Kelime:", kelime)
            break

        harf = input("Bir harf tahmin et: ").lower()

        if len(harf) != 1:
            print("Lütfen tek bir harf yaz.")
        elif harf in tahminler:
            print("Bu harfi zaten denedin.")
        else:
            tahminler.append(harf)


def main():
    while True:
        print("\n===== OYUN KÖŞESİ =====")
        print("1) Bilgi Yarışması")
        print("2) Kelime Tahmin")
        print("0) Çıkış")
        secim = input("Seçimin: ")

        if secim == "1":
            bilgi_yarismasi_oyna()
        elif secim == "2":
            kelime_tahmin_oyna()
        elif secim == "0":
            print("Görüşmek üzere!")
            break
        else:
            print("Geçersiz seçim.")


main()
