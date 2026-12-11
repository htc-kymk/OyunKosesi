from flask import Flask, jsonify, request

import yarisma

# frontend klasöründeki HTML, CSS ve JS dosyalarını da bu sunucu versin
app = Flask(__name__, static_folder="../frontend", static_url_path="")

@app.get("/")
def anasayfa():
    return app.send_static_file("index.html")

@app.get("/api/sorular")
def sorulari_ver():
    cevapsiz_sorular = []
    for soru in yarisma.SORULAR:
        # Cevapları göndermiyoruz, yoksa tarayıcıda görünürdü!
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
