// =============================================================
//  kelime.js  —  Kelime Tahmin sayfasının JavaScript'i
// =============================================================
//  Gizli kelimeyi bilmiyoruz! Kelime sunucuda (Python'da) duruyor.
//  Biz sadece harfi gönderiyoruz, sunucu bize yeni durumu söylüyor.
// =============================================================

const ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz";
const TOPLAM_HAK = 6;
let oyunBitti = false;


// Sunucuya veri gönderip cevabını alan yardımcı fonksiyon
async function sunucuyaGonder(adres, veri) {
  const cevap = await fetch(adres, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(veri),
  });
  return await cevap.json();
}


// 1) Yeni oyun: sunucudan yeni bir kelime iste
async function yeniOyun() {
  const durum = await sunucuyaGonder("/api/kelime/yeni", {});
  oyunBitti = false;
  harfDugmeleriniOlustur();
  ekraniCiz(durum);
}


// 2) Alfabedeki her harf için bir düğme yap
function harfDugmeleriniOlustur() {
  const kutu = document.getElementById("harfler");
  kutu.innerHTML = "";

  for (const harf of ALFABE) {
    const dugme = document.createElement("button");
    dugme.textContent = harf;
    dugme.id = "harf-" + harf;
    dugme.onclick = function () {
      tahminEt(harf);
    };
    kutu.appendChild(dugme);
  }
}


// 3) Bir harfe basınca sunucuya gönder
async function tahminEt(harf) {
  if (oyunBitti) {
    return;
  }
  const durum = await sunucuyaGonder("/api/kelime/tahmin", { harf: harf });
  ekraniCiz(durum);
}


// 4) Sunucudan gelen durumu ekrana yaz
function ekraniCiz(durum) {
  document.getElementById("ipucu").textContent = durum.ipucu;
  document.getElementById("gizli-kelime").textContent = durum.ekran;

  // Kalan hak kadar dolu kalp, kaybedilen hak kadar boş kalp
  const kaybedilen = TOPLAM_HAK - durum.kalan_hak;
  document.getElementById("haklar").textContent = "❤️".repeat(durum.kalan_hak) + "🤍".repeat(kaybedilen);

  // Denenen harflerin düğmelerini kapat ve renklendir
  for (const harf of durum.tahminler) {
    const dugme = document.getElementById("harf-" + harf);
    if (dugme) {
      dugme.disabled = true;
      if (durum.ekran.includes(harf)) {
        dugme.classList.add("dogru");
      } else {
        dugme.classList.add("yanlis");
      }
    }
  }

  // Oyun bitti mi?
  const mesaj = document.getElementById("mesaj");
  if (durum.kazandi) {
    mesaj.textContent = "🎉 Tebrikler, kelimeyi buldun!";
    oyunBitti = true;
  } else if (durum.kaybetti) {
    mesaj.textContent = "😢 Hakkın bitti. Kelime: " + durum.kelime;
    oyunBitti = true;
  } else {
    mesaj.textContent = "";
  }
}


// Klavyeden harfe basınca da tahmin edilsin
document.addEventListener("keydown", function (olay) {
  const harf = olay.key.toLocaleLowerCase("tr");
  if (ALFABE.includes(harf)) {
    tahminEt(harf);
  }
});


yeniOyun();
