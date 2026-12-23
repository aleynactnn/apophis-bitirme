# Apophis Bitirme Projesi – Adım 4: Etkiler, Zaman Pencereleri ve Yörünge Şekli

Notebook'lar: `12_etkiler`, `13_zaman_penceresi`, `14_yorunge_sekli`. Ortak kod: `src/etkiler.py`.

## Sorular

1. Apophis hangi etkilerle karşılaşırsa Dünya'ya daha çok yaklaşır ya da çarpma olasılığı artar?
2. Aynı etki hangi zaman diliminde daha güçlüdür?
3. Yörüngenin şekli 2029 geçişiyle nasıl değişir?

## Yöntem

- **İvme bütçesi:** Nominal yörünge 2021–2036 arasında günlük adımla yayıldı. Her adımda Güneş'in, gezegenlerin, Ay'ın, 16 asteroitin, genel göreliliğin (Güneş 1PN) ve Yarkovsky'nin ivmesi hesaplandı.
- **Kapatma deneyleri:** ASSIST'te asteroitler, Güneş J2, Dünya J2–J4 ve genel görelilik tek tek kapatıldı; A1 ve A2 sıfırlandı. Her deneyde 2029 B-plane ζ'si ve 2036 en yakın mesafesi yeniden hesaplandı.
- **Durum geçiş matrisi:** Altı varyasyonel parçacıkla tek bir yayılımda Φ(t) her 5 günde kaydedildi. t anındaki bir hız değişikliğinin karşılaşmadaki etkisi J·Φ(t_k)·Φ(t)⁻¹ ile bulundu. Kapatılamayan cisimlerin (Ay, Mars, Merkür, tek tek asteroitler) etkisi bu matrisle doğrusal olarak tahmin edildi.
- **Doğrulama:** Doğrusal yöntem doğrudan kapatma sonuçlarını tekrarladı: GR 219,01 / 219,16 km, asteroitler −0,174 / −0,173 km, Yarkovsky −63,782 / −63,783 km. 1 Ocak 2022'deki itme duyarlılığı 473 939 km/(m/s) (Adım 2: 473 940).

## Sonuçlar

### Hangi etki ne kadar?

| Etki | 2029 ζ kayması | σζ cinsinden |
|---|---|---|
| Ay (doğrusal tahmin) | +17 576 km | 15 191 |
| Mars (doğrusal tahmin) | −1 767 km | 1 528 |
| Merkür (doğrusal tahmin) | −1 128 km | 975 |
| Genel görelilik | +219,2 km | 189 |
| Yarkovsky (A2) | −63,8 km | 55 |
| Radyal itme (A1) | +18,5 km | 16 |
| Vesta | −0,52 km | 0,45 |
| Ceres | +0,41 km | 0,35 |
| 16 asteroit (toplam) | −0,17 km | 0,15 |
| Dünya J2–J4 | −0,12 km | 0,10 |
| Güneş J2 | −0,10 km | 0,09 |
| A2'nin ±1σ belirsizliği | ±0,41 km | 0,35 |

![Etkilerin 2029 ζ kayması](adim4_etki_zeta.png)

Ay, gezegenler ve genel görelilik modelde olmak zorunda; ama kütleleri ve fizikleri çok iyi bilindiği için belirsizlik kaynağı değiller. Asteroitler ve J2 terimleri 1σ'nın altında kalıyor. Belirsizliğin asıl kaynağı Yarkovsky.

### Yarkovsky ne kadar farklı olmalı?

- **2051 yakın geçiş bölgesi (+80 km):** A2'nin işaret değiştirip bugünkü büyüklüğünün yaklaşık dörtte biri olması gerekir (çarpan −0,253, A2 = +7,3×10⁻¹⁵ au/gün²). Bu, A2'nin belirsizliğinin 196 katı. O durumda bile 2051'de en yakın mesafe binlerce km olur.
- **2036 keyhole'u (−1 239,5 km):** A2'nin yaklaşık 20 kat güçlü olması gerekir (doğrusal tahmin).
- **2029'dan sonra Yarkovsky değişirse:** A2'nin işareti tersine dönse bile 2036 mesafesi 74 km, 2051 mesafesi en fazla 545 km değişiyor; 46,3 ve 6,2 milyon km'lik mesafelerin yanında önemsiz.

### Hangi zaman diliminde?

| Tarih | Konum | 2036 keyhole'u için itme | 2051 bölgesi için itme |
|---|---|---|---|
| 29 Tem 2021 | günberi | 1,61 mm/s | 0,104 mm/s |
| 7 Oca 2022 | günöte | 2,62 mm/s | 0,169 mm/s |
| 13 Şub 2025 | günberi | 2,75 mm/s | 0,177 mm/s |
| 30 Ağu 2028 | günberi | 14,8 mm/s | 0,95 mm/s |
| 8 Şub 2029 | günöte | 198 mm/s | 12,7 mm/s |

![Zaman penceresi](adim4_zaman_penceresi.png)

- Aynı itme genel olarak ne kadar erken verilirse o kadar etkili. Günberideki itme, kendisinden önceki günötedekinden bile 1,3–1,5 kat daha etkili; kendisinden sonraki günöteye göre oran 2021–2026 arasında 1,6–1,9 ve 2029'a yaklaştıkça büyüyor.
- Yarkovsky'nin 63,8 km'lik etkisinin 13,3 km'si 2021'de, 1,4 km'si 2028'de birikiyor.
- 2029 geçişinden sonra verilen bir itmenin 2036 geçişine etkisi, öncesinde verilenden yaklaşık 39 000 kat küçük. Bu oran Adım 2'deki gerilme katsayısıyla (≈ 38 000) aynı mertebede.

### Yörüngenin şekli

| | a (au) | e | i (°) | q (au) | Q (au) | P (yıl) |
|---|---|---|---|---|---|---|
| 1 Mart 2029 | 0,9223 | 0,1912 | 3,342 | 0,7460 | 1,0987 | 0,8858 |
| 1 Haziran 2029 | 1,1031 | 0,1891 | 2,221 | 0,8945 | 1,3117 | 1,1586 |

![Yörünge şekli](adim4_yorunge_sekli.png)

![Dünya'ya uzaklık](adim4_mesafe_2021_2058.png)

2029'dan sonra 2058'e kadar en yakın geçişler: 27 Mart 2036 (46,3 milyon km), 24 Ağustos 2044 (12,0 milyon km), 20 Nisan 2051 (6,2 milyon km).

## Sınırlar

- Ay ve gezegenlerin etkisi doğrusal tahmin; büyüklük mertebesini gösterir.
- 2036 keyhole'u için gereken Yarkovsky çarpanı ve itmeler doğrusal tahmin; ξ kayması hesaba katılmadı.
- Yarkovsky A2 sabit kabul edildi; 2029'daki dönüş değişimi yalnızca A2'yi çarparak denendi.
