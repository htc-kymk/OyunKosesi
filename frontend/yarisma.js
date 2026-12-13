// =============================================================
//  yarisma.js  —  Bilgi Yarışması sayfasının JavaScript'i
// =============================================================
//  Python ile JavaScript'i karşılaştır:
//
//    Python                      JavaScript
//    x = 5                       let x = 5;
//    def topla(a, b):            function topla(a, b) {
//        return a + b                return a + b;
//                                }
//    if x > 3:                   if (x > 3) { ... }
//    for s in liste:             for (const s of liste) { ... }
//
//  Bu dosya hesap yapmaz! Doğru mu yanlış mı, sunucuya (Python'a) sorar.
// =============================================================

let sorular = [];      // sunucudan gelecek sorular
let siradaki = 0;      // kaçıncı sorudayız (0'dan başlar)
let dogruSayisi = 0;
let yanlisNumaralar = []; // yanlış yapılan soruların numaraları


// Sunucuya veri gönderip cevabını alan yardımcı fonksiyon
async function sunucuyaGonder(adres, veri) {
  const cevap = await fetch(adres, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(veri),
  });
  return await cevap.json();
}


// 1) Sayfa açılınca soruları sunucudan al
async function oyunuBaslat() {
  const cevap = await fetch("/api/sorular");
  sorular = await cevap.json();
  soruyuGoster();
}


// 2) Sıradaki soruyu ve şıklarını ekrana yaz
function soruyuGoster() {
  const soru = sorular[siradaki];

  document.getElementById("ilerleme").textContent = "Soru " + (siradaki + 1) + " / " + sorular.length;
  document.getElementById("konu").textContent = soru.konu;
  document.getElementById("soru").textContent = soru.soru;

  // Sorunun kodu varsa göster, yoksa kutuyu gizle
  const kodKutusu = document.getElementById("kod");
  kodKutusu.textContent = soru.kod;
  kodKutusu.hidden = (soru.kod === "");

  document.getElementById("geri-bildirim").textContent = "";
  document.getElementById("sonraki").hidden = true;

  // Şıkları düğme olarak ekle
  const kutu = document.getElementById("siklar");
  kutu.innerHTML = "";

  for (const sik of soru.siklar) {
    const dugme = document.createElement("button");
    dugme.textContent = sik;
    dugme.className = "sik";
    dugme.onclick = function () {
      cevapVer(dugme, sik);
    };
    kutu.appendChild(dugme);
  }
}


// 3) Bir şıkka tıklanınca sunucuya sor: doğru mu?
async function cevapVer(tiklananDugme, secilen) {
  const sonuc = await sunucuyaGonder("/api/cevap", {
    soru_no: siradaki,
    secilen: secilen,
  });

  // Bütün şıkları kapat, doğru olanı yeşil yap
  for (const dugme of document.querySelectorAll(".sik")) {
    dugme.disabled = true;
    if (dugme.textContent === sonuc.cevap) {
      dugme.classList.add("dogru");
    }
  }

  if (sonuc.dogru) {
    dogruSayisi = dogruSayisi + 1;
    document.getElementById("geri-bildirim").textContent = "✅ Doğru!";
  } else {
    tiklananDugme.classList.add("yanlis");
    yanlisNumaralar.push(siradaki);     // Python'daki append'in aynısı
    document.getElementById("geri-bildirim").textContent = "❌ Yanlış!";
  }

  document.getElementById("sonraki").hidden = false;
}


// 4) "Sonraki soru" düğmesi
function sonrakiSoru() {
  siradaki = siradaki + 1;

  if (siradaki < sorular.length) {
    soruyuGoster();
  } else {
    oyunuBitir();
  }
}


// 5) Sorular bitince puanı ve mesajı sunucudan al
async function oyunuBitir() {
  const sonuc = await sunucuyaGonder("/api/sonuc", {
    dogru_sayisi: dogruSayisi,
    yanlis_numaralar: yanlisNumaralar,
  });

  document.getElementById("oyun").hidden = true;
  document.getElementById("sonuc").hidden = false;
  document.getElementById("sonuc-yazisi").textContent =
    sorular.length + " sorudan " + dogruSayisi + " tanesini bildin.";
  document.getElementById("puan").textContent = sonuc.puan + " puan";
  document.getElementById("mesaj").textContent = sonuc.mesaj;

  // Yanlış yapılan konuları liste olarak göster
  if (sonuc.konular.length > 0) {
    const liste = document.getElementById("konular");
    for (const konu of sonuc.konular) {
      const satir = document.createElement("li");
      satir.textContent = konu;
      liste.appendChild(satir);
    }
    document.getElementById("konular-kutusu").hidden = false;
  }
}


oyunuBaslat();
