SORULAR = [
    # ---------------- Değişkenler ----------------
    {
        "konu": "Değişkenler",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "x = 5\nx = x + 3\nprint(x)",
        "siklar": ["5", "3", "8", "53"],
        "cevap": "8",
    },
    {
        "konu": "Değişkenler",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": 'isim = "Ali"\nprint("Merhaba " + isim)',
        "siklar": ["Merhaba isim", "Merhaba Ali", "MerhabaAli", "Hata verir"],
        "cevap": "Merhaba Ali",
    },

    # ---------------- Matematik işlemleri ----------------
    {
        "konu": "Matematik işlemleri",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "print(7 + 3 * 2)",
        "siklar": ["20", "13", "12", "17"],
        "cevap": "13",
    },
    {
        "konu": "Matematik işlemleri",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "print(17 // 5)",
        "siklar": ["3", "3.4", "2", "5"],
        "cevap": "3",
    },
    {
        "konu": "Matematik işlemleri",
        "soru": "Bu kod ekrana ne yazdırır? (% kalanı verir)",
        "kod": "print(17 % 5)",
        "siklar": ["3", "2", "3.4", "5"],
        "cevap": "2",
    },

    # ---------------- if / else ----------------
    {
        "konu": "if / else",
        "soru": "İki şeyin eşit olup olmadığını kontrol etmek için hangisi kullanılır?",
        "kod": "",
        "siklar": ["=", "==", "!=", "=>"],
        "cevap": "==",
    },
    {
        "konu": "if / else",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": 'yas = 15\nif yas >= 18:\n    print("Yetişkin")\nelse:\n    print("Çocuk")',
        "siklar": ["Yetişkin", "Çocuk", "Hiçbir şey yazmaz", "Hata verir"],
        "cevap": "Çocuk",
    },
    {
        "konu": "if / else",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": 'puan = 75\nif puan >= 90:\n    print("A")\nelif puan >= 70:\n    print("B")\nelse:\n    print("C")',
        "siklar": ["A", "B", "C", "B ve C"],
        "cevap": "B",
    },

    # ---------------- Döngüler ----------------
    {
        "konu": "Döngüler",
        "soru": "Bu kod ekrana hangi sayıları yazdırır?",
        "kod": "for i in range(3):\n    print(i)",
        "siklar": ["1 2 3", "0 1 2", "0 1 2 3", "3"],
        "cevap": "0 1 2",
    },
    {
        "konu": "Döngüler",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "toplam = 0\nfor sayi in [2, 4, 6]:\n    toplam = toplam + sayi\nprint(toplam)",
        "siklar": ["6", "12", "246", "0"],
        "cevap": "12",
    },

    # ---------------- Listeler ----------------
    {
        "konu": "Listeler",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": 'meyveler = ["elma", "armut", "muz"]\nprint(meyveler[1])',
        "siklar": ["elma", "armut", "muz", "Hata verir"],
        "cevap": "armut",
    },
    {
        "konu": "Listeler",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "liste = [3, 7]\nliste.append(5)\nprint(liste)",
        "siklar": ["[3, 7]", "[5, 3, 7]", "[3, 7, 5]", "[3, 5, 7]"],
        "cevap": "[3, 7, 5]",
    },

    # ---------------- Fonksiyonlar ----------------
    {
        "konu": "Fonksiyonlar",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "def kare(x):\n    return x * x\n\nprint(kare(4))",
        "siklar": ["8", "16", "44", "x * x"],
        "cevap": "16",
    },
    {
        "konu": "Fonksiyonlar",
        "soru": "Bu kod ekrana ne yazdırır?",
        "kod": "def topla(a, b):\n    return a + b\n\nsonuc = topla(2, 3) * 2\nprint(sonuc)",
        "siklar": ["5", "10", "7", "232"],
        "cevap": "10",
    },
    {
        "konu": "Fonksiyonlar",
        "soru": "Bu koddaki SON print ne yazdırır?",
        "kod": "def yaz(x):\n    print(x)\n\nsonuc = yaz(5)\nprint(sonuc)",
        "siklar": ["5", "None", "0", "Hata verir"],
        "cevap": "None",
    },
]


def cevap_dogru_mu(soru, secilen):
    """Seçilen şık doğru cevap mı? True ya da False döner."""
    if secilen == soru["cevap"]:
        return True
    else:
        return False


def puan_hesapla(dogru_sayisi):
    """Her doğru cevap 10 puan."""
    return dogru_sayisi * 10


def sonuc_mesaji(dogru_sayisi, soru_sayisi):
    """Başarı yüzdesine göre bir mesaj seçer."""
    yuzde = dogru_sayisi / soru_sayisi * 100

    if yuzde == 100:
        return "Mükemmel! Python temellerini çok iyi biliyorsun!"
    elif yuzde >= 70:
        return "Çok iyi! Birkaç konuyu tekrar etmen yeterli."
    elif yuzde >= 40:
        return "Fena değil, aşağıdaki konuları tekrar edelim."
    else:
        return "Henüz başındayız, konuları birlikte tekrar edeceğiz."


def tekrar_edilecek_konular(yanlis_sorular):
    """Yanlış yapılan soruların konularını, her konuyu BİR KEZ yazarak verir."""
    konular = []
    for soru in yanlis_sorular:
        if soru["konu"] not in konular:
            konular.append(soru["konu"])
    return konular