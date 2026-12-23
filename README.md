# Apophis 2029: yörünge belirsizliği, keyhole analizi ve sapma duyarlılığı

Bitirme projesi · Aleyna Çetin · Danışman: Doç. Dr. İhsan Pençe

(99942) Apophis 13 Nisan 2029'da Dünya'nın merkezinden 38 011 km uzaktan geçecek. Bu çalışma JPL'in yörünge çözümünü (#220) ASSIST/REBOUND ile yayarak:

1. 2029 geçişini JPL ile aynı hassasiyette yeniden hesaplar (Adım 1),
2. belirsizliği 2029 B-plane'ine taşır ve 2036 keyhole'unu bulur (Adım 2),
3. Yarkovsky etkisinin payını ve Apophis'i keyhole'a götürecek en küçük itmeyi hesaplar (Adım 3),
4. hangi fiziksel etkinin ve hangi zaman diliminin Apophis'i Dünya'ya daha çok yaklaştırabileceğini ölçer, yörüngenin şeklini çizer (Adım 4).

Çalışma karşı-olgusal bir duyarlılık analizidir: Apophis'in bilinen bir çarpma riski yoktur.

## Simülatör

[![Simülatörden kısa bir gösterim: yörünge, 2029 geçişi, hedef düzlemi, keyhole'lar ve "Kendin dene" bölümü](docs/simulator.gif)](docs/simulator.html)

[`docs/simulator.html`](docs/simulator.html) projeyi adım adım anlatan etkileşimli bir sayfa (Türkçe ve İngilizce).

- **Nasıl açılır:** Repo bilgisayarındaysa `docs/simulator.html` dosyasına çift tıkla. GitHub'dan bakıyorsan yukarıdaki bağlantıya gir, "Download raw file" düğmesiyle indir ve inen dosyayı tarayıcıda aç. Tek dosyadır, internet gerektirmez.
- **Ne gösterir:** 2029 geçişi, hedef düzlemi, keyhole'lar, gereken itme ve kuvvetler. Her adımın altında "Nasıl hesapladım?" kutusu, ilgili kod ve kaynaklar var.
- **"Kendin dene":** İtme tarihini, itmenin büyüklüğünü ve Yarkovsky etkisini değiştirip 2036 ve 2051'de ne olacağını gösterir. Temmuz 2021 itmeleri 649 yörüngenin tam hesabından gelir (`15_simulator_verisi`); diğer tarihlerde sonuç yaklaşıktır.

## Ana sonuçlar

| Büyüklük | Sonuç |
|---|---|
| 2029 en yakın mesafe | 38 011,3 km (JPL: 38 011,5 km) |
| 2029 B-plane (ξ, ζ) | 9 475 / 47 362 km; σζ = 1,16 km |
| Yörünge | a 0,922 → 1,103 au, P 0,886 → 1,159 yıl (Aten → Apollo) |
| 2036 keyhole'u | nominalden −1 239,5 km (1 071σ), genişlik 614 m |
| 2051 yakın geçiş bölgesi | nominalden +80 km (69σ); en yakın 8 474 km, çarpma yok |
| Yarkovsky'nin 2029 ζ'ye etkisi | 63,8 km (55σ); belirsizliği 0,41 km |
| Genel göreliliğin etkisi | 219 km (189σ) |
| Asteroitler, Güneş J2, Dünya J2–J4 | her biri 0,2 km'nin altında (< 0,2σ) |
| En verimli itme anı | 24 Temmuz 2021 (29 Temmuz günberisine yakın), hareket doğrultusunda |
| 2036 keyhole'u için en küçük itme | 1,61 mm/s (Temmuz 2021); 14,8 mm/s (Ağustos 2028 günberisi) |
| 2051 bölgesi için en küçük itme | 0,10 mm/s (2021) |

Ayrıntılar: [`docs/adim1_rapor.md`](docs/adim1_rapor.md), [`docs/adim2_rapor.md`](docs/adim2_rapor.md), [`docs/adim3_rapor.md`](docs/adim3_rapor.md), [`docs/adim4_rapor.md`](docs/adim4_rapor.md).

## Kurulum

Python 3.10 veya üstü.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

`jpl_small_bodies_de441_n16` paketi yaklaşık 520 MB'lık efemeris dosyasını indirir.

## Çalıştırma sırası

| Notebook | İçerik | Süre (Mac) |
|---|---|---|
| `00_veri_indirme` | JPL SBDB, Horizons ve CAD verileri (`data/raw/`) | < 1 dk |
| `00_kurulum_testi` | ASSIST ve efemeris kurulumu | < 1 dk |
| `01`–`04` | Adım 1: T1–T4 doğrulama testleri | ~3 dk |
| `05`–`08` | Adım 2: B-plane, Monte Carlo bulutu, rezonanslar, keyhole taraması | ~10 dk |
| `09`–`11` | Adım 3: Yarkovsky, varyasyonel türevler, Δv optimizasyonu | ~5 dk |
| `12_etkiler` | Adım 4: ivme bütçesi, etkileri tek tek kapatma, Yarkovsky taraması | ~1 dk |
| `13_zaman_penceresi` | Adım 4: itmenin ve Yarkovsky'nin zamana göre etkisi | < 1 dk |
| `14_yorunge_sekli` | Adım 4: yörünge şekli, geçiş yolu, 2021–2058 uzaklık | < 1 dk |
| `15_simulator_verisi` | Simülatörün verisi: 649 itmenin 2036 ve 2051 sonuçları | ~9 dk (Linux) |

Hepsini sırayla çalıştırmak için (`00_veri_indirme` hariç; JPL verileri `data/raw/` içinde hazır, yeniden indirmek gerekmez):

```bash
for nb in notebooks/00_kurulum_testi.ipynb notebooks/0[1-9]*.ipynb notebooks/1*.ipynb; do
  jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1200 "$nb"
done
```

**Tekrarlanabilirlik:** 22 Aralık 2026'da repo temiz bir Linux ortamına (Python 3.13) yeniden kuruldu ve `00_veri_indirme` dışındaki bütün notebook'lar baştan çalıştırıldı. Raporlardaki sonuçlar aynı çıktı. Tek belirgin fark T1'deki konum farkı: Mac'te 98 m, Linux'ta 28 m; ikisi de 1 km sınırının çok altında.

## Klasörler

- `src/`: ortak kod (`bplane`, `keyhole`, `optimizasyon`, `etkiler`, ...)
- `notebooks/`: her adımın hesapları, sırayla
- `data/raw/`: JPL'den indirilen veriler (elle değiştirilmez)
- `data/processed/`: notebook'ların ürettiği tablolar
- `docs/`: raporlar, şekiller ve simülatör

## Sözleşme tablosu

Projenin bütün kodu bu kurallara uyar.

| Konu | Kural | Neden |
|---|---|---|
| Merkez | Güneş Sistemi kütle merkezi | ASSIST bu merkezle çalışır |
| Eksenler | Ekvatoral ICRF | ASSIST ve Horizons `FRAME` |
| Birimler | au ve au/gün (1 au = 149 597 870,7 km) | ASSIST'in birimleri |
| Zaman ölçeği | TDB | Düzgün akan zaman |
| ASSIST zamanı | `t = JD(TDB) − 2451545,0` | `ephem.jd_ref` = 2451545,0 |
| Açılar | Dosyada derece, kodda radyan | SBDB derece verir, REBOUND radyan bekler |
| Ham veri | Elle düzenlenmez, dosya adında indirme tarihi olur | JPL çözümleri güncellenir |

## Veri ve araçlar

- Yörünge çözümü ve kovaryans: JPL SBDB, çözüm #220, 24 Ekim 2026'da indirildi.
- Efemeris: DE440 ve sb441-n16 (16 büyük asteroit).
- Yayılım: [ASSIST](https://github.com/matthewholman/assist) 1.2.3 ve [REBOUND](https://github.com/hannorein/rebound) 4.6.0.
