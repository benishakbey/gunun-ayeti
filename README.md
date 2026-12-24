# Günün Ayeti

macOS masaüstünde duran, her gün bir **ayet**, bir **hadis** ve bir **dua** gösteren küçük bir widget.

![Beş tasarım yan yana: Cam, Gece ve altın, Mushaf sayfası, Zümrüt, Lale](tasarimlar.png)

- 192 ayet, 131 hadis, 89 dua: Arapçası, Türkçesi ve kaynağıyla
- Gece yarısı kendiliğinden değişir, internet gerektirmez
- Beş tasarım, ayarlanabilir boyut
- Masaüstünde, pencerelerin arkasında durur

## Kurulum

macOS 15 veya üstü ve Xcode Komut Satırı Araçları gerekir (tam Xcode gerekmez). Araçlar yoksa:

```bash
xcode-select --install
```

Depoyu indirdikten sonra klasörün içinde:

```bash
zsh derle.sh
```

Oluşan `Günün Ayeti.app` dosyasını Uygulamalar klasörüne taşıyıp aç.

Uygulama, derlendiği Mac'in işlemcisi için derlenir ve Apple geliştirici hesabıyla imzalı değildir. Hazır `.app` dosyasını başka bir Mac'e gönderirsen macOS ilk açılışta uyarabilir; Sistem Ayarları > Gizlilik ve Güvenlik bölümünden izin verilir.

## Kullanım

| İstediğin | Nasıl |
| --- | --- |
| Taşımak | Boş bir yerinden tutup sürükle |
| Boyutlandırmak | Sağ alt köşeden çek ya da trackpad'de iki parmağını aç/kapat |
| Tasarımı değiştirmek | Üstteki palet simgesi |
| Başka günlere bakmak | Üstteki oklar |
| Metni kopyalamak | Metnin üstüne gel, çıkan düğmeye bas |
| Arapçayı gizlemek, Mac açılınca başlatmak, kapatmak | Sağ tık menüsü |

## Metin eklemek

Metinler [icerik.json](icerik.json) içindedir ve [icerik_olustur.py](icerik_olustur.py) ile üretilir. Listelere ekleme yaptıktan sonra:

```bash
zsh kaynak_indir.sh
python3 icerik_olustur.py kaynaklar icerik.json
zsh derle.sh
```

Betik her Arapça metni kaynağında arar; bulamazsa hata verip durur.

## Kaynaklar

- **Kur'an metni:** [Tanzil Project](https://tanzil.net) (Copyright (C) 2007-2021 Tanzil Project, CC BY 3.0), [Al Quran Cloud](https://alquran.cloud/api) üzerinden
- **Ayet meali:** Elmalılı Hamdi Yazır (sadeleştirilmiş), aynı kaynaktan. Birkaç yazım ve noktalama hatası düzeltildi. Tanzil, sunduğu mealler için **ticari olmayan kullanım** şartı koyar.
- **Hadislerin Arapçası:** [fawazahmed0/hadith-api](https://github.com/fawazahmed0/hadith-api). Numaralar bu kaynaktaki numaralardır; başka baskılarda farklı olabilir.

> [!IMPORTANT]
> Hadislerin ve duaların Türkçesi, Arapçasına bakılarak yapay zekâ (Claude) yardımıyla yazıldı. Resmî bir çeviri değildir ve bir uzman tarafından kontrol edilmemiştir. Hata görürsen issue aç. Dinî konularda asıl kaynağa ve ehline başvur.
