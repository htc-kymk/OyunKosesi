# =============================================================
#  sunucu.py  —  OYUNLARI WEB'DE OYNAMAK (BACKEND)
# =============================================================
#  Çalıştırmak için (backend klasöründe):   python3 sunucu.py
#  Sonra tarayıcıda:                          http://127.0.0.1:5000
#
#  terminal.py   ->  input() ile sorar,        print() ile cevap verir
#  sunucu.py     ->  tarayıcıdan istek alır,   JSON ile cevap verir
#
#  Fonksiyonlar AYNI: yarisma.py ve kelime_oyunu.py'ye hiç dokunmadık!
# =============================================================

from flask import Flask, jsonify, request

import yarisma
import kelime_oyunu

# frontend klasöründeki HTML, CSS ve JS dosyalarını da bu sunucu versin
app = Flask(__name__, static_folder="../frontend", static_url_path="")


@app.get("/")
def anasayfa():
    return app.send_static_file("index.html")


# =============================================================
#  BİLGİ YARIŞMASI
# =============================================================

@app.get("/api/sorular")
def sorulari_ver():
    # Cevapları göndermiyoruz, yoksa tarayıcıda görünürdü!
    cevapsiz_sorular = []
    for soru in yarisma.SORULAR:
        cevapsiz_sorular.append({
            "konu": soru["konu"],
            "soru": soru["soru"],
            "kod": soru["kod"],
            "siklar": soru["siklar"],
        })
    return jsonify(cevapsiz_sorular)


@app.post("/api/cevap")
def cevabi_kontrol_et():
    gelen = request.get_json()            # örnek: {"soru_no": 0, "secilen": "Ankara"}
    soru = yarisma.SORULAR[gelen["soru_no"]]
    dogru = yarisma.cevap_dogru_mu(soru, gelen["secilen"])
    return jsonify({"dogru": dogru, "cevap": soru["cevap"]})


@app.post("/api/sonuc")
def sonucu_ver():
    gelen = request.get_json()            # örnek: {"dogru_sayisi": 7, "yanlis_numaralar": [2, 5]}
    dogru_sayisi = gelen["dogru_sayisi"]
    soru_sayisi = len(yarisma.SORULAR)

    # Yanlış yapılan soruların numaralarından soruların kendisini bul
    yanlis_sorular = []
    for numara in gelen["yanlis_numaralar"]:
        yanlis_sorular.append(yarisma.SORULAR[numara])

    return jsonify({
        "puan": yarisma.puan_hesapla(dogru_sayisi),
        "mesaj": yarisma.sonuc_mesaji(dogru_sayisi, soru_sayisi),
        "konular": yarisma.tekrar_edilecek_konular(yanlis_sorular),
    })


# =============================================================
#  KELİME TAHMİN
# =============================================================
#  Oyunun o anki durumunu bu iki değişkende tutuyoruz.

kelime = ""
ipucu = ""
tahminler = []


def oyun_durumu():
    """Tarayıcıya gönderilecek bilgileri bir sözlükte toplar."""
    durum = {
        "ipucu": ipucu,
        "ekran": kelime_oyunu.gizli_kelime(kelime, tahminler),
        "kalan_hak": kelime_oyunu.kalan_hak(kelime, tahminler),
        "tahminler": tahminler,
        "kazandi": kelime_oyunu.kazandi_mi(kelime, tahminler),
        "kaybetti": kelime_oyunu.kalan_hak(kelime, tahminler) == 0,
    }
    # Oyun bittiyse kelimeyi de gösterelim
    if durum["kazandi"] or durum["kaybetti"]:
        durum["kelime"] = kelime
    return durum


@app.post("/api/kelime/yeni")
def yeni_kelime():
    global kelime, ipucu, tahminler
    secilen = kelime_oyunu.kelime_sec()
    kelime = secilen["kelime"]
    ipucu = secilen["ipucu"]
    tahminler = []
    return jsonify(oyun_durumu())


@app.post("/api/kelime/tahmin")
def harf_tahmin_et():
    gelen = request.get_json()            # örnek: {"harf": "a"}
    harf = gelen["harf"].lower()

    if harf not in tahminler:
        tahminler.append(harf)
    return jsonify(oyun_durumu())


if __name__ == "__main__":
    app.run(debug=True)
