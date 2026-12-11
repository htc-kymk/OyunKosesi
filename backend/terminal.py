import yarisma

def bilgi_yarismasi_oyna():
    print("\n=== PYTHON BİLGİ YARIŞMASI ===")
    dogru_sayisi = 0
    yanlis_sorular = []

    for soru in yarisma.SORULAR:
        print()
        print(f"[{soru['konu']}] {soru['soru']}")

        #Sorunun kodu varsa biraz daha girintili şekilde yazdır.
        if soru["kod"] != "":
            print()
            for satir in soru["kod"].split("\n"):
                print("    " + satir)
            print()

        # Şıkları 1, 2, 3, 4 diye numaralandırarak yazdır        
        numara = 1
        for secenek in soru["siklar"]:
            print(f"  {numara}) {secenek}")
            numara = numara + 1

        secim = input("Cevabın (1-4): ")

        # Kullanıcı 1-4 dışında bir şey yazarsa tekrar sor
        while secim not in ["1", "2", "3", "4"]:
            secim = input("Lütfen 1, 2, 3 veya 4 seçeneklerinden birini seçiniz: ")

        secilen = soru["siklar"][int(secim) - 1]

        if yarisma.cevap_dogru_mu(soru, secilen):
            print("Doğru!!!")
            dogru_sayisi = dogru_sayisi + 1
        else:
            print("Yanlış! Doğru cevap:", soru["cevap"])
            yanlis_sorular.append(soru)

    soru_sayisi = len(yarisma.SORULAR)
    print()
    print(f"{soru_sayisi} sorudan {dogru_sayisi} tanesini bildin.")
    print("Puanın: ", yarisma.puan_hesapla(dogru_sayisi))
    print(yarisma.sonuc_mesaji(dogru_sayisi, soru_sayisi))

    konular = yarisma.tekrar_edilecek_konular(yanlis_sorular)
    if len(konular) > 0:
        print("Tekrar etmen gereken konular:")
        for konu in konular:
            print("  -", konu)


def main():
    while True:
        print("\n=== OYUN KÖŞESİ ===")
        print("1) Bilgi Yarışması")
        print("0) Çıkış")
        secim = input("Seçimin: ")

        if secim == "1":
            bilgi_yarismasi_oyna()
        elif secim == "0":
            print("Görüşmek üzere!")
            break
        else:
            print("Geçersiz seçim.")

main()