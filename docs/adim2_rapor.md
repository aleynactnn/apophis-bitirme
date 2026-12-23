# Apophis Bitirme Projesi – Adım 2: B-plane ve Keyhole Analizi

**Çalışma tarihi:** 6 Aralık 2026
**Veri:** JPL #220 yörünge çözümü, 24 Ekim 2026'da indirildi (SBDB, Horizons, CAD)
**Notebook'lar:** 05_bplane_2029, 06_mc_bplane, 07_yorunge_rezonans, 08_keyhole_tarama

## 1. Amaç

2029 yakın geçişinin B-plane üzerindeki konumunu ve belirsizliğini bulmak, 2036 ve 2051 rezonans dönüşlerine karşılık gelen bölgeleri belirlemek ve Apophis'in bu bölgelere uzaklığını belirsizlik cinsinden ifade etmek.

## 2. Yöntem

- **B-plane:** En yakın andaki Dünya merkezli konum ve hızdan hiperbol, gelen asimptot yönü S ve B vektörü hesaplandı. ζ ekseni, Dünya'nın Güneş'e göre hızının düzlemdeki izdüşümünün tersi; ξ ekseni ona dik (Valsecchi ve ark. 2003). Kod: `src/bplane.py`.
- **En yakın an:** 10 dakikalık, sonra 1 dakikalık örnekleme ve üç noktadan parabol (`src/keyhole.py`, `yakin_gecis`).
- **Etkin kesit:** b⊕ = R⊕ · √(1 + 2GM / (R⊕ v∞²)).
- **Monte Carlo:** JPL kovaryansından (8×8, epoch 1 Ocak 2021) 1000 örnek, tohum 42.
- **ζ'yi kaydırma:** 1 Ocak 2022'de hareket yönünde küçük itme. Ölçülen oran: 10⁻⁴ m/s → Δζ = 47,394 km, Δξ = 0,192 km. İtme yalnızca farklı yörüngeler üretmek için bir ölçü aleti olarak kullanıldı.
- **Keyhole:** ζ29 önce 10 km, sonra 0,5 km adımlarla tarandı. ζ36'ya doğru uydurulup ζ36 = 0 noktası merkez alındı. Genişlik = 2036 etkin kesit kirişi / gerilme.

ξ, iki yörüngenin birbirine en fazla ne kadar yaklaşabildiğini (yolun geometrisini), ζ ise asteroidin buluşma noktasına Dünya'ya göre erken mi geç mi geldiğini (zamanlamayı) gösterir. ζ > 0 olması Apophis'in Dünya'nın arkasından geçtiği anlamına gelir.

## 3. Sonuçlar

| Büyüklük | Sonuç | Karşılaştırma |
|---|---|---|
| 2029 en yakın an, q | JD 2462240,407092, 38 011,4 km | CAD: 38 011,5 km |
| v∞ / en yakın andaki hız | 5,8414 / 7,423 km/s | CAD: 5,8414 / 7,42 km/s |
| 2029 ξ, ζ, b | 9 475,0 / 47 362,2 / 48 300,6 km | Farnocchia 2013: ξ = 9 486 km |
| Etkin kesit b⊕ | 13 773 km (2,16 R⊕) | |
| 2029'da çarpma için gereken ζ kayması | 37 366 km | |
| σ_ξ, σ_ζ, korelasyon | 0,473 km / 1,157 km / −0,115 | NASA 2021: "birkaç kilometre" |
| Periyot öncesi / sonrası | 0,8858 / 1,1586 yıl (a: 0,9223 → 1,1031 au) | Aten → Apollo |
| 2100'e kadar 0,05 au içindeki geçiş | 2051, 6,21 milyon km | |
| 2036 keyhole merkezi | Δζ29 = −1 239,469 km | Farnocchia 2013 (297 km düzeltmeyle): ≈ −1 247 km |
| 2036 keyhole genişliği | 614 m | Farnocchia 2013, Tablo 4: 616 m |
| Gerilme dζ36/dζ29 | −38 068 | |
| 2051 yakın geçiş bölgesi | Δζ29 ≈ +80 km (2 km adım) | Farnocchia 2013 (297 km düzeltmeyle): ≈ +77 km |
| 2051'de mümkün en yakın mesafe | 8 474 km (1,33 R⊕); ξ51 ≈ 16 400 km > b⊕ | Farnocchia 2013: çarpma mümkün değil |
| Gereken itme (1 Ocak 2022) | 2051: +1,69×10⁻⁴ m/s, 2036: −2,62×10⁻³ m/s | Wiegert 2024 ile aynı mertebe |
| Güvenlik payı | 2051: 69σ, 2036: 1 071σ | |

![2029 B-plane](adim2_bplane_2029.png)

![Monte Carlo bulutu](adim2_mc_bulut.png)

![2036 taraması](adim2_keyhole_2036.png)

**2029'da neden çarpma yok?** ξ = 9 475 km, etkin kesitten (b⊕ = 13 773 km) küçük; yani iki yörünge geometrik olarak çarpacak kadar yakın geçiyor. Çarpmayı engelleyen zamanlama: ζ = 47 362 km olduğu için nokta (b = 48 301 km) dairenin çok dışında. Çarpma için ζ'nin yaklaşık 37 400 km küçük olması gerekirdi; belirsizlik yaklaşık 1 km.

**Bulut neden ζ yönünde uzun?** Gözlemler yörüngenin şeklini ve duruşunu, dolayısıyla ξ'yi çok iyi belirliyor. En az bilinen şey asteroidin yörünge üzerinde tam olarak nerede olduğu, yani zamanlama; bu da ζ'ye yansıyor (σ_ζ ≈ 2,5 σ_ξ).

**Periyot neden uzadı, 2036 neden listede yok?** Apophis Dünya'nın arkasından geçtiği için Dünya onu hareket yönünde öne çekiyor; Güneş'e göre hızlanıyor, yörüngesi büyüyor ve periyot 0,886 yıldan 1,159 yıla çıkıyor. 2036'da buluşmak için 7 yılda tam 6 tur, yani 1,16667 yıllık periyot gerekiyor. Nominal periyot biraz kısa olduğu için Apophis 7 yılda 6,042 tur atıyor ve buluşma noktasına 15 derece erken varıyor; bu yüzden 2036'da yakın geçiş yok. 22 yılda ise 18,989 tur atıyor (4 derece geride); 2051'deki 6,2 milyon km'lik geçiş buradan geliyor.

**Keyhole neden bu kadar dar, 2051'de neden çarpma yok?** Keyhole genişliği, Dünya'nın 2036'daki etkin kesit kirişinin (yaklaşık 23 000 km) gerilmeye (yaklaşık 38 000) bölünmesiyle bulunuyor: 2029'daki 1 m 2036'da 38 km'ye dönüştüğü için 2029 tahtasında yalnızca yaklaşık 0,6 km'lik bir şerit kalıyor. 2051 bölgesinde ise ξ51 ≈ 16 400 km, etkin kesitten (≈ 13 800 km) büyük; zamanlama ne olursa olsun çarpma geometrik olarak mümkün değil, en fazla 8 474 km'ye yaklaşılabiliyor.

## 4. Literatürle karşılaştırma

- Farnocchia ve ark. (2013) konumları kendi 2029 nominaline göre veriyor (ζ = 47 659,24 km). Bugünkü JPL #220 nominali 47 362,2 km, fark 297 km. Bu fark düzeltildiğinde 2036 keyhole'u ≈ −1 247 km (bu çalışmada −1 239,5), 2051 kümesi ≈ +77 km (bu çalışmada +80) çıkıyor. Genişlik 616 m'ye karşı 614 m.
- Wiegert (2024) itmeleri 2021–2029 arasında farklı zamanlarda veriyor; oranı 5–7×10⁵ km/(m/s). Bu çalışmadaki oran 4,7×10⁵ km/(m/s), itme tek bir anda. Yalnızca mertebe karşılaştırması.

## 5. Sınırlar

- Yalnızca iki rezonans (2036 ve 2051) incelendi.
- 2068 gibi ikinci kuşak keyhole'lar birkaç metre genişliğinde (Farnocchia 2013, Tablo 4: 2068 için 2,25 m); 2051 geçişi farkları yeniden büyüttüğü için kilometre adımlı taramayla çözülemez, kapsam dışında bırakıldı.
- Periyot hesabı iki cisim yaklaşımı.
- Güvenlik payı doğrusal ve normal dağılımlı belirsizlik varsayımına dayanıyor; 69σ "olasılık fiilen sıfır" anlamında okunmalı, sayısal bir olasılık olarak değil.
- Yarkovsky etkisinin 2029 sonrası belirsizliği bu adımda incelenmedi; [Adım 3](adim3_rapor.md) ve [Adım 4](adim4_rapor.md)'te ele alındı.
- Platform: Notebook'lar Mac'te (venv) çalıştırıldı (06'daki 1000 örnek 220 s). Keyhole merkezi (−1 239,469 km) ve genişliği (614 m) Linux sonucuyla birebir aynı; ince taramadaki ζ36 değerleri birkaç km farklı, bu da 38 000 katlık gerilme nedeniyle beklenen bir durum.

## 6. Sonuç

Apophis'in 2029 B-plane belirsizliği yaklaşık 1 km (σ_ζ = 1,16 km). İncelenen iki bölgeden 2051 yakın geçiş bölgesi 80 km, 2036 keyhole'u 1 240 km uzakta, yani 69σ ve 1 071σ. Bu, NASA/JPL'in 2021'de Apophis'i risk listesinden çıkarmasıyla tutarlı; ancak bu çalışma yalnızca iki bölgeye bakıyor.

[Adım 3](adim3_rapor.md) bu altyapıyla Yarkovsky (A2) belirsizliğinin etkisini ve küçük bir hız değişikliğinin (Δv) bu bölgelere uzaklığı nasıl değiştirdiğini inceliyor. Bu adımda ζ'yi kaydırmak için kullanılan itme oranı (47,4 km / 10⁻⁴ m/s) oradaki Δv optimizasyonunun başlangıç noktası.
