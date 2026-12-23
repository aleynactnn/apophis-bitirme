# Apophis Bitirme Projesi – Adım 3: Yarkovsky ve Δv Analizi

**Çalışma tarihi:** 13 Aralık 2026
**Veri:** JPL #220 yörünge çözümü, 24 Ekim 2026'da indirildi
**Notebook'lar:** 09_yarkovsky, 10_turev_tarih, 11_optimizasyon (Mac, venv)

## 1. Amaç

Yarkovsky etkisinin (A2) belirsizliğinin Apophis'in 2029 B-plane konumuna etkisini ölçmek; Apophis'i 2036 keyhole'una götürmek için gereken en küçük hız değişikliğini (tarih, yön, büyüklük) gradyan tabanlı ve global (differential evolution) iki yöntemle bulup karşılaştırmak. Çalışma karşı-olgusal bir duyarlılık analizidir: Apophis'in bilinen bir çarpma riski yoktur, itme sistemin hassasiyetini ölçmek için kullanılan bir araçtır.

## 2. Yöntem

- **A2 duyarlılığı:** Diğer yedi parametre sabitken A2 ±1σ ve ±3σ (σ = 1,86×10⁻¹⁶ au/gün²) değiştirildi. Ayrıca JPL kovaryansından üretilen 1000 örnekte (tohum 42, Adım 2 ile aynı örnekler) 2029 ζ değerleri A2'ye göre regresyonla incelendi. A2 ±3σ için 2036 keyhole'unun konumu Adım 2'deki tarama yöntemiyle yeniden bulundu.
- **Türevler:** ASSIST varyasyonel denklemleriyle (`add_variation(testparticle=0)`) itme anındaki R, T, N yönlerinde 1 m/s'lik değişimin 2029 (ξ, ζ)'ye etkisi hesaplandı. B-plane'in konum ve hıza türevi sayısal (merkezi fark) alındı. Sonuç sonlu farkla (10⁻⁵ ve 10⁻⁴ m/s) kontrol edildi.
- **Tarih taraması:** Mart 2021 – Mart 2029 arasında 30 günde bir, 2036 keyhole'una (Δζ29 = −1 239,469 km) ulaşmak için gereken en küçük itme |Δζ| / |dζ/dΔv| ile hesaplandı.
- **Gradyan yöntemi:** En verimli tarih `minimize_scalar` ile, o tarihteki Δv en küçük normlu Newton adımıyla bulundu. Hedef önce 2029 ζ'si, sonra doğrudan ζ36 = 0.
- **Differential evolution:** SciPy `differential_evolution`; değişkenler itme tarihi ve yönün iki açısı, büyüklük her aday için türevsiz sekant yöntemiyle. popsize 8, 20 kuşak, seed 1; hedefe 0,3 km'den uzak kalana ceza.

Varyasyonel denklemler, itme anındaki küçük bir hız değişiminin 2029'daki konum ve hıza etkisini yörüngeyle birlikte tek entegrasyonda taşıyor; B-plane türeviyle birleşince doğrudan dζ/dΔv'yi veriyor. Sonlu fark yavaş ama bağımsız bir yöntem; varyasyonel parçacıklar yanlış ayarlandığında hata vermeden yanlış sonuç ürettiği için (kasıtlı hata: −9,85×10⁴, doğrusu +4,7394×10⁵) iki yöntemin uyuşması sonucun güvenilir olduğunu gösteriyor.

## 3. Sonuçlar

| Büyüklük | Sonuç | Karşılaştırma |
|---|---|---|
| A2 ±1σ → Δζ29 (diğerleri sabit) | ±0,409 km (±3σ: ±1,226 km); Δξ ±0,003 km | σ_ζ = 1,16 km (Adım 2) |
| A2 = 0 / A1 = 0 (diğerleri sabit) | Δζ = +63,8 / −18,5 km | yeniden uydurma değil, bkz. Sınırlar |
| A2'nin ζ varyansındaki payı (1000 örnek) | %77 (korelasyon 0,876; eğim 0,995 km/σ) | A1: %0 |
| A2 ±3σ → 2036 keyhole'unun kayması | ~2 m (+0,0022 / −0,0024 km) | keyhole genişliği 614 m |
| dζ/dΔv (R, T, N), 1 Ocak 2022 | +4,13×10³ / +4,7394×10⁵ / −1,71×10² km/(m/s) | |
| dξ/dΔv (R, T, N) | +1,30×10³ / +1,95×10³ / +4,75×10³ km/(m/s) | |
| Sonlu fark (T) | 4,7394×10⁵ km/(m/s) (10⁻⁵ ve 10⁻⁴ m/s) | Adım 2: 47,394 km / 10⁻⁴ m/s |
| Kasıtlı hata (testparticle yok) | −9,85×10⁴ km/(m/s) | doğrusu +4,7394×10⁵ |
| En verimli itme tarihi (tarama) | JD 2459420,5 (25 Temmuz 2021), 1,607×10⁻³ m/s, T payı 1,000 | 9 yerel en iyinin hepsi günberinin ±26 günü içinde |
| Newton, 2029 hedefi | 1,6073×10⁻³ m/s, 1 adım; 2036'da 3,24 R⊕ ıskalıyor | |
| Newton, 2036 hedefi | **1,6063×10⁻³ m/s** (JD 2459420,17), 1 adım; 2036'da 2 092 km = 0,33 R⊕ | |
| Differential evolution | JD 2459419,60, **1,6078×10⁻³ m/s**; 360 amaç değerlendirmesi, 1 080 yörünge, ~2 dk | aynı 2029 hedefli gradyan sonucundan (1,6073×10⁻³ m/s) 0,58 gün ve %0,03 farklı |

![A2 ve ζ](adim3_a2_zeta.png)

![Tarih taraması](adim3_tarih_tarama.png)

## 4. Tartışma

**Yarkovsky ne zaman önemli?** 2036 keyhole'u için önemli olan 2029'dan önceki Yarkovsky. Hareket yönündeki bu küçük ivme 2021–2029 arasında birikip Apophis'in 2029'a varış zamanını, dolayısıyla ζ'yi değiştiriyor; ζ varyansının %77'si A2 ile açıklanıyor (korelasyon 0,876). Bu pay A2'nin yörünge elemanlarıyla ilişkisini de içeriyor; A2 tek başına 1σ değişince ζ yalnızca 0,41 km kayıyor. A2 ±3σ değişince Apophis tahtada 1,2 km kayarken 2036 keyhole'unun kendisi yalnızca ~2 m kayıyor. Yani kayan keyhole değil, Apophis'in tahtadaki noktası. (2068 gibi daha uzun vadeli ve daha dar keyhole'larda 2029 sonrası Yarkovsky'nin önemi artar; bu adımda incelenmedi.)

**Neden hareket yönünde ve günberide?** ζ zamanlamayı ölçtüğü için en etkili itme, Apophis'in periyodunu değiştiren hareket yönündeki itme; radyal itme yaklaşık yüz kat zayıf, düzleme dik itme ise ξ'yi değiştiriyor. Hareket yönündeki itme yörüngenin büyük yarı eksenini cismin o anki hızıyla orantılı değiştirir (Δa ≈ 2a²·v·Δv/GM). Apophis günberide en hızlı olduğu için aynı Δv orada en büyük periyot değişimini yaratıyor; tarama eğrisindeki her vadi bir günberi geçişine denk geliyor (9 yerel en iyinin hepsi günberinin ±26 günü içinde). Uzay araçlarının itkiyi günberide vermesinin (Oberth etkisi) nedeni de aynı.

**2029 hedefi neden yetmedi?** Keyhole'un 2029 tahtasındaki yeri (Δζ29 = −1 239,469 km) Adım 2'de 1 Ocak 2022'deki T itmesiyle bulunmuştu; o itme ξ29'u −5,0 km, Temmuz 2021 itmesi ise −6,6 km kaydırıyor. Keyhole tahtada yatay bir şerit değil, eğik bir yay (Valsecchi daireleri) olduğu için ξ değişince keyhole'un ζ'deki yeri de değişiyor: 1,6 km'lik ξ farkı yaklaşık 0,8 km'lik ζ farkı demek, bu da 38 000 katlık gerilmeyle 2036'da ~29 000 km'ye büyüyor (3,24 R⊕ ıskalama). Doğrudan ζ36 = 0 hedeflenince Newton tek adımda düzeltti ve itme yalnızca %0,06 değişti.

**H3: iki yöntem.** Gradyan + Newton ile differential evolution aynı 2029 hedefi için aynı çözüme ulaştı: tarih farkı 0,58 gün, |Δv| farkı %0,03 (1,6073 ve 1,6078 mm/s). DE türev kullanmadan ve hangi vadinin en derin olduğunu bilmeden sekiz yıllık aralığın tamamında arama yaptı; bedeli 1 080 yörünge hesabı ve yaklaşık 2 dakika. Gradyan yöntemi birkaç düzine hesapla birkaç saniyede bitti ama aramaya doğru vadiden başlaması gerekiyordu (bunu tarih taramasından biliyordu). Türev güvenilir ve başlangıç iyi biliniyorsa gradyan, çok vadili ya da türevi zor problemlerde DE; en iyisi ikisini birlikte kullanmak.

**Gezegen savunması açısından:** Aynı hesap tersinden okunduğunda keyhole'dan uzaklaştırmak için gereken Δv'yi verir. Apophis'in 2029 belirsizliği keyhole'lardan çok uzakta olduğu için (Adım 2: 69σ ve 1 071σ) bu yalnızca yöntemin bir gösterimidir.

## 5. Sınırlar

- A2 = 0 ve A1 = 0 deneyleri gözlemlere yeniden uydurma değildir; elemanlar sabit tutulup tek parametre silinmiştir.
- İtme tek seferlik ve anlıktır; gerçek bir saptırma görevi (itki süresi, araç kütlesi, çarpma verimi) modellenmedi.
- Yalnızca 2036 keyhole'u hedeflendi; 2051 bölgesi ve ikinci kuşak keyhole'lar kapsam dışında.
- Tarih taraması 30 günlük adımla yapıldı; en verimli gün ayrıca `minimize_scalar` ile inceltildi.
- Differential evolution sınırlı kuşakla ve yalnızca 2029 hedefiyle çalıştı; aynı hedefteki gradyan sonucundan %0,03 büyük.
- ASSIST varyasyonel denklemlerinde üç ayar sessizce yanlış sonuç veriyor (`testparticle=0`, varyasyonel parçacıklar için `particle_params`, okunan ana `sim.integrate` ile tam gitme). Kod bu üçüne uyuyor ve sonuç sonlu farkla doğrulandı.

## 6. Sonuç

2029 B-plane'deki ζ varyansının yaklaşık dörtte üçü Yarkovsky parametresiyle (A2) açıklanıyor; A2'nin 2029 sonrası etkisi 2036 keyhole'unun yerini yalnızca birkaç metre değiştiriyor. Apophis'i 2036 keyhole'una götürmek için en az 1,61 mm/s'lik, hareket yönünün tersine ve günberi geçişine yakın (24 Temmuz 2021; günberi 29 Temmuz) bir itme gerekirdi. Gradyan tabanlı yöntem ile differential evolution bu çözüme bağımsız olarak ulaştı (0,58 gün ve %0,03 fark); H3 hipotezi desteklendi.

Projenin çekirdek soruları (2029 belirsizliği, B-plane, keyhole'lar, Yarkovsky duyarlılığı ve Δv optimizasyonu) bu adımla cevaplandı. Hangi etkinin ve hangi zaman diliminin daha önemli olduğu [Adım 4](adim4_rapor.md)'te inceleniyor.
