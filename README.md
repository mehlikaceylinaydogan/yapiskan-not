<div align="center">

# 📝 Not Kâğıdı

**Masaüstünde duran, pastel renkli bir yapışkan not kâğıdı**
*Windows, Mac ve Linux için · 🌍 Uygulamada dil seçeneği var: Türkçe ya da İngilizce (sağ alttaki TR düğmesi)*<br>
*📚 [Masaüstü Defterleri](#-masaüstü-defterleri-ailesi) ailesinden*

</div>

| 🪟 Windows | 🍎 Mac | 🐧 Linux |
|:-:|:-:|:-:|
| <img src="docs/onizleme.png" width="250" alt="Windows"> | <img src="mac-linux/onizleme-mac.png" width="250" alt="Mac"> | <img src="mac-linux/onizleme-linux.png" width="250" alt="Linux"> |
| **[⬇️ YapiskanNot.rmskin](https://github.com/mehlikaceylinaydogan/yapiskan-not/releases/latest/download/YapiskanNot.rmskin)** | **[Kurulum ↓](#-mace-kurulum)** | **[Kurulum ↓](#-linuxa-kurulum)** |

## 🎨 Görünüm: Pastel ya da Sade, Açık ya da Koyu

<img src="docs/gorunumler.png" alt="Pastel açık, Pastel koyu, Sade açık, Sade koyu">

- **Pastel:** el yazısı başlık, yumuşak pastel renkler, süslü simgeler.
- **Sade (Grafit):** antrasit başlık, düz çizgiler, tek bir canlı vurgu rengi (limon, turkuaz, nane, kehribar ya da mor).
- İkisinin de **Açık** ve **Koyu** modu var: başlıktaki **✿** (tasarım) ve **☾ / ☀** (mod) düğmeleriyle değiştirirsin; Windows'ta da Mac/Linux'ta da aynı.
- Notların ve diğer ayarların değişmez, yalnızca görünüm değişir.

---

## 💭 Neden yaptık?

Aklına gelen küçük işi bir yere yazmak için not uygulaması açmak bile fazla geliyor. Not Kâğıdı masaüstünde duruyor: dokun, yaz, Enter. Masaüstü Defterleri ailesinden: Ders Defteri, Takvim Defteri ve Alışkanlık Defteri ile yan yana bir set gibi durur.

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

## 🪟 Windows'a kurulum

1. Önce ücretsiz [Rainmeter](https://www.rainmeter.net/)'ı kur. **Launch Rainmeter on startup** işaretli kalsın.
2. Yukarıdaki dosyayı indir, çift tıkla ve **Install**'a bas. Not kâğıdı masaüstünde belirir; tutup sürükleyerek taşıyabilirsin.

> Enter'a basmadan kutunun dışına tıklarsan yazdığın eklenmez.

## 🍎 Mac'e kurulum

Ek bir widget programı gerekmez; Not Kâğıdı kendi küçük uygulamasıyla masaüstünde durur, Windows'taki gibi görünür ve ekranda aynı oranda yer kaplar.

1. **[⬇️ YapiskanNot-Mac-Linux.zip](https://github.com/mehlikaceylinaydogan/yapiskan-not/releases/latest/download/YapiskanNot-Mac-Linux.zip)** dosyasını indir ve çift tıkla. Açılan klasörde **mac-linux** klasörü var.
2. **Terminal**'i aç (Spotlight'ta ⌘ Boşluk, "Terminal" yaz).
3. `bash ` yaz (sonunda bir boşluk), Finder'dan **mac-linux/mac/kur.sh** dosyasını Terminal penceresine sürükle bırak, **Enter**'a bas.
4. İlk seferde Mac "geliştirici araçları" kurmak isteyebilir: **Yükle**'ye bas, bitince 3. adımı tekrarla.

Menü çubuğunda 📝 simgesi çıkar: oradan açıp küçültebilir, "Bilgisayar açılınca başlasın"ı açıp kapatabilirsin. Uygulama senin Mac'inde derlendiği için "tanınmayan geliştirici" uyarısı çıkmaz. Kaldırmak için: `bash mac-linux/mac/kaldir.sh`

## 🐧 Linux'a kurulum

1. **[⬇️ YapiskanNot-Mac-Linux.zip](https://github.com/mehlikaceylinaydogan/yapiskan-not/releases/latest/download/YapiskanNot-Mac-Linux.zip)** dosyasını indir ve aç (ya da depoyu `git clone` ile al).
2. Klasörde terminal aç: `bash mac-linux/linux/kur.sh`

Gerekli paketleri kendisi kurar (Ubuntu, Debian, Mint, Pop!_OS, Fedora, Arch, openSUSE). Bilgisayar açılınca kendiliğinden gelir, uygulamalar menüsünde **Not Kâğıdı** olarak durur. Kaldırmak için: `bash mac-linux/linux/kaldir.sh`

Ayrıntılar: [mac-linux/README.md](mac-linux/README.md)

## 🔒 Notların nerede duruyor?

Notların yalnızca senin bilgisayarında, Rainmeter'ın ayar klasöründe `YapiskanNot-notlar.txt` dosyasında durur (genelde `C:\Users\<sen>\AppData\Roaming\Rainmeter\`). Widget'ı güncellesen ya da yeniden kursan bile silinmez. Seçtiğin renk de hatırlanır.

## 🛠️ Sorun çıkarsa

- **Widget bulanık görünüyorsa (ekran ölçeği %125, %150 gibiyse):** Windows Rainmeter'ı resim gibi büyütüyordur. `C:\Program Files\Rainmeter\Rainmeter.exe` dosyasına sağ tıkla → **Özellikler** → **Uyumluluk** → **Yüksek DPI ayarlarını değiştir** → **Yüksek DPI ölçekleme davranışını geçersiz kıl**'ı işaretle ve **Uygulama**'yı seç. Rainmeter'ı kapatıp yeniden aç: widget keskinleşir, biraz da küçülür. Eski boyutuna getirmek için alttaki %100 düğmesinden %125'i seç; widget o boyutta baştan çizilir, bulanıklaşmaz.

## 📚 Masaüstü Defterleri ailesi

Bu uygulama **Masaüstü Defterleri** ailesinden. Dördü aynı Pastel ve Sade tasarımı paylaşır, Windows, Mac ve Linux'ta çalışır ve masaüstünde yan yana bir set gibi durur.

| | Uygulama | Ne işe yarar? |
|:-:|---|---|
| 🎀 | [Ders Defteri](https://github.com/mehlikaceylinaydogan/ders-defteri) | Moodle ödevleri, teslim tarihleri ve ders notları |
| 📅 | [Takvim Defteri](https://github.com/mehlikaceylinaydogan/takvim-defteri) | Google ya da Apple Takvim'e tek tıkla etkinlik ekleme |
| ✅ | [Alışkanlık Defteri](https://github.com/mehlikaceylinaydogan/aliskanlik-defteri) | Alışkanlık takibi, seri ve 21 gün hedefi |
| 📝 | **Not Kâğıdı** (bu sayfa) | Masaüstünde duran pastel renkli yapışkan not kâğıdı |

## 📁 İçindekiler

- `YapiskanNot.rmskin`: kurulum dosyası
- 🪟 `rainmeter/YapiskanNot/`: skin'in kendisi
- `tools/`: skin'i üreten betik (`build.py`), Lua kodu ve önizleme çizimi
- `mac-linux/`: Mac ve Linux sürümü
  - `mac/`: Mac uygulaması (Swift) ve kurulum betiği
  - `linux/`: Linux uygulaması (GTK) ve kurulum betiği
  - `web/`: widget'ın arayüzü (iki platformda ortak)
  - `test/`, `docs/mac-test/`: GitHub'ın Mac sunucusundaki otomatik deneme ve ekran görüntüleri

## Fontlar

Nunito ve Cormorant Garamond, SIL Open Font License 1.1 ile dağıtılır.
