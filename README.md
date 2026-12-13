# Oyun Köşesi

İki küçük oyun: **Bilgi Yarışması** ve **Kelime Tahmin**.
Aynı Python fonksiyonlarıyla hem terminalde hem tarayıcıda oynanır.

## Dosyalar

```
oyun-kosesi/
├── backend/                ← PYTHON
│   ├── yarisma.py          ← sorular + yarışma fonksiyonları
│   ├── kelime_oyunu.py     ← kelimeler + kelime oyunu fonksiyonları
│   ├── terminal.py         ← oyunları terminalde oynatır
│   └── sunucu.py           ← oyunları web'de oynatır (Flask)
│
└── frontend/               ← TARAYICI
    ├── index.html          ← ana sayfa (oyun seçimi)
    ├── yarisma.html / .js  ← bilgi yarışması sayfası
    ├── kelime.html / .js   ← kelime tahmin sayfası
    └── style.css           ← bütün sayfaların görünümü
```

## Çalıştırma

Terminalde oynamak için:

```bash
cd backend
python3 terminal.py
```

Web'de oynamak için (bir kere `pip3 install flask` gerekir):

```bash
cd backend
python3 -m flask --app sunucu run --debug
```


Sonra tarayıcıda **http://127.0.0.1:5000** adresini açın.

## Kendi sorunu / kelimeni eklemek

- Yeni soru: `backend/yarisma.py` içindeki `SORULAR` listesine bir sözlük daha ekle.
- Yeni kelime: `backend/kelime_oyunu.py` içindeki `KELIMELER` listesine ekle (küçük harfle).

Hem terminal hem web sitesi yeni soruyu/kelimeyi otomatik kullanır.
