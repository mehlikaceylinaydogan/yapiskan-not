<div align="center">

# 📝 Yapışkan Not

**Masaüstünde duran, pastel renkli bir yapışkan not kâğıdı**
*A pastel sticky note for your Windows desktop*

<img src="docs/onizleme.png" width="300" alt="Yapışkan Not önizleme">

## ⬇️ [Tek tıkla indir: YapiskanNot.rmskin](https://github.com/mehlikaceylinaydogan/yapiskan-not/raw/main/YapiskanNot.rmskin)

</div>

---

## 💭 Neden yaptık?

Aklına gelen küçük işi bir yere yazmak için not uygulaması açmak bile fazla geliyor. Yapışkan Not masaüstünde duruyor: dokun, yaz, Enter. Ders Defteri, Takvim Defteri ve Alışkanlık Defteri'nin kardeşi.

## ✨ Neler yapıyor?

- ✍️ **Not ekle:** "Yazmak için dokun" kutusuna tıkla, yaz, **Enter**.
- ✏️ **Düzenle:** notun yazısına tıkla, değiştir, **Enter**. Yazıyı tamamen silip Enter'a basarsan not kalkar.
- ♡ **Bitti:** soldaki kalbe dokun, yazının üstü çizilir. Bir daha dokunursan geri alır.
- × **Sil:** sağdaki **×**'e dokun, "Sil?" yazınca bir daha dokun.
- 🧹 **Bitenleri temizle:** üstü çizili notların hepsini birden siler (iki dokunuş).
- ➖ **Küçült:** sağ üstteki **–** notu başlığa indirir, **+** geri açar.
- 🎨 **5 renk:** pembe, sarı, mavi, yeşil, lila
- 🌍 **Dil:** sağ alttaki **TR** düğmesi İngilizce yapar.

Kâğıda en fazla 12 not sığar; uzun notlar 3 satıra kadar kayar.

## 🚀 Kurulum

1. Önce ücretsiz [Rainmeter](https://www.rainmeter.net/)'ı kur. **Launch Rainmeter on startup** işaretli kalsın.
2. Yukarıdaki dosyayı indir, çift tıkla ve **Install**'a bas. Not kâğıdı masaüstünde belirir; tutup sürükleyerek taşıyabilirsin.

> Enter'a basmadan kutunun dışına tıklarsan yazdığın eklenmez.

## 🍎🐧 Mac ve Linux

Yapışkan Not Mac'te ve Linux'ta da çalışır, ek bir widget programı gerekmez. Görünüşü Windows'takiyle aynı, ekranda da aynı oranda yer kaplar. Notlar, renkler ve dil seçimi Windows'takiyle aynı.

<img src="mac-linux/onizleme-mac.png" width="420" alt="Mac'te Yapışkan Not">

**Mac:** Bu depoyu indir (yeşil **Code** › **Download ZIP**), ZIP'i aç. **Terminal**'de `bash ` yaz, **mac-linux/mac/kur.sh** dosyasını Terminal'e sürükle bırak, **Enter**'a bas.

**Linux:** Depoyu indir, klasörde terminal aç: `bash mac-linux/linux/kur.sh`. Gereken paketleri kendisi kurar (Ubuntu, Debian, Mint, Fedora, Arch, openSUSE).

Ayrıntılar ve kaldırma: [mac-linux/README.md](mac-linux/README.md)

## 🔒 Notların nerede duruyor?

Notların yalnızca senin bilgisayarında, Rainmeter'ın ayar klasöründe `YapiskanNot-notlar.txt` dosyasında durur (genelde `C:\Users\<sen>\AppData\Roaming\Rainmeter\`). Widget'ı güncellesen ya da yeniden kursan bile silinmez. Seçtiğin renk de hatırlanır.

## 🌍 English

A pastel sticky note for Windows (Rainmeter). Tap to write, press Enter to add, tap ♡ to tick, × twice to delete. Five colours, Turkish or English (the **TR** button). Notes stay on your computer.

## 📁 İçindekiler

- `YapiskanNot.rmskin`: kurulum dosyası
- `rainmeter/YapiskanNot/`: skin'in kendisi
- `tools/`: skin'i üreten betik (`build.py`), Lua kodu ve önizleme çizimi

## Fontlar

Nunito ve Cormorant Garamond, SIL Open Font License 1.1 ile dağıtılır.
