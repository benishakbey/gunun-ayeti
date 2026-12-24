<div align="center">

# Günün Ayeti

**macOS masaüstünde her gün bir ayet, bir hadis ve bir dua.**

[![Türkçe](https://img.shields.io/badge/Türkçe-aktif-1F6449?style=flat-square)](README.md)
[![English](https://img.shields.io/badge/English-README-2D3748?style=flat-square)](README.en.md)
[![العربية](https://img.shields.io/badge/العربية-README-2D3748?style=flat-square)](README.ar.md)

![macOS 15+](https://img.shields.io/badge/macOS-15%2B-000000?style=flat-square&logo=apple&logoColor=white)
![Swift 5](https://img.shields.io/badge/Swift-5%20%2F%20SwiftUI-F05138?style=flat-square&logo=swift&logoColor=white)
![Diller](https://img.shields.io/badge/Diller-TR%20%7C%20EN%20%7C%20AR-B48A3C?style=flat-square)
![Çevrimdışı](https://img.shields.io/badge/Çalışma-Çevrimdışı-0F4A3C?style=flat-square)
![İçerik](https://img.shields.io/badge/İçerik-192%20Ayet%20•%20131%20Hadis%20•%2089%20Dua-6B1F2E?style=flat-square)

<br>

<img src="tasarimlar.png" alt="Beş tasarım yan yana: Cam, Gece ve altın, Mushaf sayfası, Zümrüt, Lale" width="100%">

<br>

*Beş farklı tasarım yan yana: Cam · Gece ve altın · Mushaf sayfası · Zümrüt · Lale*

</div>

---

## Öne Çıkan Özellikler

- **Zengin Günlük İçerik:** 192 ayet, 131 hadis ve 89 dua — tamamı Arapça aslı, Türkçe meali/çevirisi, İngilizce çevirisi ve kaynak bilgisiyle.
- **Üç Dil & Doğal Arapça (RTL) Arayüz:** Tek tıkla **Türkçe**, **İngilizce** ve **Arapça** arasında geçiş. Arapça modunda tüm arayüz, tarih biçimi ve ok yönleri doğal sağdan sola (RTL) düzene geçer.
- **Akıllı ve Çevrimdışı Döngü:** İnternet bağlantısı gerektirmez; gece yarısı kendiliğinden yenilenir. Liste bitmeden hiçbir metin tekrar etmez.
- **Beş Özgün Tasarım:** Açık/koyu masaüstlerine uyum sağlayan **Cam** temasıyla birlikte dört özel renk paleti.
- **Sakin Masaüstü Deneyimi:** Pencerelerin arkasında, masaüstü simgelerinin hemen üzerinde durur; istediğiniz yere sürükleyip boyutlandırabilirsiniz.
- **Tek Tıkla Kopyalama:** Her bölümün üstüne gelip çıkan simgeyle metni kaynağıyla birlikte aktif dilde panoya kopyalayabilirsiniz.

## Desteklenen Diller

| Dil | Arayüz ve Tarih | Gösterilen Metinler | Yazı Yönü |
| --- | --- | --- | --- |
| **Türkçe** | Tamamen Türkçe (`tr_TR`) | Arapça aslı + Türkçe meal/çeviri + Türkçe kaynak *(Arapça gizlenebilir)* | Soldan sağa (LTR) |
| **English** | Tamamen İngilizce (`en_US`) | Arapça aslı + İngilizce çeviri + İngilizce kaynak *(Arapça gizlenebilir)* | Soldan sağa (LTR) |
| **العربية** | Tamamen Arapça (`ar`) | Yalnızca Arapça aslı + Arapça kaynak *(tekrarsız sade görünüm)* | Sağdan sola (RTL) |

> [!TIP]
> İlk açılışta widget macOS sistem dilinizi (`tr`, `en`, `ar`) otomatik olarak algılar ve varsayılan dili seçer. Sonrasında seçiminiz kaydedilir.

## Tasarımlar

| Tasarım | Görünüm |
| --- | --- |
| **Cam** | macOS saydam cam efekti, açık ve koyu modla otomatik uyum |
| **Gece ve altın** | Derin lacivert zemin ve ince altın çerçeve |
| **Mushaf sayfası** | Sıcak kâğıt tonu, yeşil-altın çift kenarlık |
| **Zümrüt** | Zümrüt yeşili zemin üzerinde silik sekiz köşeli yıldız deseni |
| **Lale** | Bordo zemin ve ince altın-kehribar çerçeve |

## Kurulum

**Gereksinimler:** macOS 15 veya üstü ve Xcode Komut Satırı Araçları *(tam Xcode gerekmez)*.

Komut Satırı Araçları kurulu değilse:

```bash
xcode-select --install
```

Depoyu indirip klasörün içinde derleyin:

```bash
git clone https://github.com/benishakbey/gunun-ayeti.git
cd gunun-ayeti
zsh derle.sh
```

Oluşan **`Günün Ayeti.app`** uygulamasını **Uygulamalar** klasörüne taşıyıp açabilirsiniz.

> [!NOTE]
> Uygulama derlendiği Mac'in işlemcisi için üretilir ve Apple geliştirici hesabıyla imzalı değildir. Hazır `.app` dosyasını başka bir Mac'e gönderirseniz macOS ilk açılışta uyarabilir; **Sistem Ayarları > Gizlilik ve Güvenlik** bölümünden izin verebilirsiniz.

## Kullanım

| İşlem | Nasıl Yapılır? |
| --- | --- |
| **Taşımak** | Boş bir alanından tutup sürükleyin |
| **Boyutlandırmak** | Sağ alt köşedeki tutamacı çekin veya trackpad'de iki parmağınızla büyütüp küçültün |
| **Dili değiştirmek** | Üstteki küre (🌐) simgesine tıklayın veya sağ tık menüsünden **Dil** seçin |
| **Tasarımı değiştirmek** | Üstteki palet (🎨) simgesine tıklayın veya sağ tık menüsünden **Tasarım** seçin |
| **Başka günlere bakmak** | Üstteki yön oklarını kullanın; **Bugün** düğmesiyle bugüne dönün |
| **Metni kopyalamak** | Bölümün üzerine gelin ve beliren kopyala simgesine tıklayın |
| **Diğer ayarlar** | Sağ tık menüsünden Arapçayı gizleyebilir, Mac açılışında başlatabilir veya widget'ı kapatabilirsiniz |

## İçerik Eklemek ve Özelleştirmek

Tüm metinler [icerik.json](icerik.json) dosyasında tutulur ve [icerik_olustur.py](icerik_olustur.py) betiğiyle üretilir. Listelere yeni ayet, hadis veya dua ekledikten sonra (hem Türkçe hem İngilizce alanlarıyla):

```bash
zsh kaynak_indir.sh
python3 icerik_olustur.py kaynaklar icerik.json
zsh derle.sh
```

Betik her Arapça metni indirdiği birincil kaynaklarda arar; eşleşmeyen bir metin olursa hata verip durur ve tüm alanların eksiksiz olduğunu doğrular.

## Kaynaklar ve Lisans Notları

- **Kur'an Arapça metni:** [Tanzil Project](https://tanzil.net) (`quran-simple`, Copyright (C) 2007–2021 Tanzil Project, CC BY 3.0) — [Al Quran Cloud](https://alquran.cloud/api) üzerinden.
- **Türkçe ayet meali:** Elmalılı Hamdi Yazır (sadeleştirilmiş), aynı kaynaktan (`tr.yazir`). Birkaç yazım ve noktalama hatası düzeltildi. Tanzil, sunduğu mealler için **ticari olmayan kullanım** şartı koyar.
- **İngilizce ayet meali:** Saheeh International, aynı kaynaktan (`en.sahih`). Tırnak ve satır sonu noktalama işaretleri tutarlı biçimde temizlendi.
- **Hadislerin Arapçası:** [fawazahmed0/hadith-api](https://github.com/fawazahmed0/hadith-api). Hadis numaraları bu kaynaktaki numaralardır; farklı baskılarda değişiklik gösterebilir.

> [!IMPORTANT]
> Hadislerin ve duaların **Türkçe** ve **İngilizce** çevirileri, Arapça asıllarına bakılarak yapay zekâ yardımıyla hazırlanmıştır. Resmî bir tercüme değildir ve bir uzman tarafından denetlenmemiştir. Hata görürseniz lütfen issue açın. Dinî konularda asıl kaynağa ve ehline başvurun.
