# Apophis Bitirme Projesi – Adım 1: Teknik Doğrulama



**Çalışma tarihi:** 24 Ekim 2026  

**Kullanılan araçlar:** Python, REBOUND, ASSIST, NumPy, Pandas, Matplotlib, NASA/JPL SBDB, Horizons ve CAD



---



## 1. Amaç



Bu çalışmanın amacı, (99942) Apophis asteroidinin 13 Nisan 2029 tarihinde Dünya'ya gerçekleştireceği yakın geçişi incelemek amacıyla geliştirilen sayısal hesaplama altyapısını doğrulamaktır.



Bu kapsamda dört temel test gerçekleştirilmiştir:



- **T1:** ASSIST'in resmi Apophis örneğinin çalıştırılması.

- **T2:** Apophis yörüngesinin 2029 yılına kadar sayısal olarak ilerletilmesi ve JPL Horizons ile karşılaştırılması.

- **T3:** Yörünge elemanlarının ASSIST tarafından kullanılan Kartezyen koordinat sistemine dönüştürülmesi.

- **T4:** Kovaryans matrisi kullanılarak Monte Carlo belirsizlik analizinin gerçekleştirilmesi.



Elde edilen sonuçlar NASA/JPL referans verileriyle karşılaştırılmıştır.



## 2. Gerçekleştirilen Testler



### T1 – ASSIST Örnek Testi



ASSIST'in resmi Apophis örneği kullanılarak asteroidin hareketi sayısal olarak hesaplanmıştır.



Hesaplanan son konum ile örnekte verilen JPL referans konumu arasındaki fark **98,47 metre** bulunmuştur.



Ayrıca 10.000 örnekleme noktası kullanılarak Dünya–Apophis mesafesinin zamana bağlı değişimi çizdirilmiştir.



Kaba zaman ızgarasında en küçük mesafe yaklaşık 39.283 km olarak elde edilmiştir. Bu değer gerçek en yakın yaklaşma mesafesinden büyüktür; çünkü yaklaşık 52,49 dakikalık örnekleme aralığı yakın geçişin tam minimum anını yakalayacak kadar küçük değildir.



**Sonuç:** ASSIST örneğinin JPL ile konum farkı 1 km'nin altında bulunmuş ve T1 doğrulama ölçütü sağlanmıştır.



### T2 – Yörünge Yayılımı ve JPL Horizons Karşılaştırması



Apophis'in JPL Horizons verilerinden alınan başlangıç konum ve hız bileşenleri kullanılmıştır.



REBOUND–ASSIST yardımıyla asteroidin hareketi 2029 yılına kadar hesaplanmıştır.



Hesaplanan yörünge, JPL Horizons'un verdiği konumlarla karşılaştırılmıştır.



**Sonuçlar:**



- En büyük konum farkı: 0,957 km

- Hesaplanan en yakın yaklaşma mesafesi: 38.011,325 km

- JPL referans mesafesi: 38.011,460 km

- Mesafe farkı: −0,135 km

- Hesaplanan en yakın yaklaşma zamanı: JD 2462240.4070919314

- JPL referans zamanı: JD 2462240.407092



Hesaplanan en yakın yaklaşma mesafesi, JPL'in yaklaşık 38.008,18–38.014,74 km aralığındaki 3σ mesafe sınırları içerisinde kalmıştır.



Yakın geçiş öncesinde konum farkı oldukça küçükken, geçiş sonrasında farkın arttığı gözlenmiştir. Bu davranış, Dünya'nın güçlü kütleçekimsel etkisinin küçük yörünge farklılıklarını büyütebilmesiyle uyumludur.



### T3 – Koordinat Dönüşümü



NASA/JPL SBDB servisinden alınan altı yörünge elemanı Kartezyen konum ve hız bileşenlerine dönüştürülmüştür.



Dönüşüm üç aşamada gerçekleştirilmiştir:



1. Yörünge elemanlarından Güneş merkezli ekliptik konum ve hız hesaplanmıştır.

2. Koordinatlar yaklaşık 23,44° döndürülerek ekvatoral koordinatlara çevrilmiştir.

3. Güneş'in kütle merkezli konum ve hızı eklenerek ASSIST ile uyumlu koordinatlar elde edilmiştir.



**Doğrulama sonuçları:**



| Test | Konum farkı |

|---|---:|

| 2026 ana epoch | 0,038385 km |

| 2021 kovaryans epoch'u | 0,001380 km |



Her iki testte de konum farkı 1 km'den küçüktür.



2021 kovaryans epoch'undaki yaklaşık 1,38 metrelik fark, Monte Carlo başlangıç koşullarında kullanılan dönüşümün doğruluğunu desteklemektedir.



### T4 – Monte Carlo Belirsizlik Analizi



JPL SBDB servisinden alınan 2021 epoch'una ait 8×8 kovaryans matrisi kullanılarak 1000 olası Apophis yörüngesi örneklenmiştir.



Örnekleme, sekiz parametrenin belirsizliklerini ve aralarındaki korelasyonları dikkate alacak biçimde yapılmıştır:



`e, q, tp, node, peri, i, A1, A2`



Her örneğin başlangıç konum ve hızı hesaplanmış, ardından REBOUND–ASSIST ile 2029 yakın geçişine kadar ilerletilmiştir.



Tekrarlanabilirlik için NumPy rastgele sayı üretecinde **42** tohumu kullanılmıştır.



**Monte Carlo sonuçları:**



| Ölçüm | Sonuç |

|---|---:|

| Örnek sayısı | 1000 |

| Ortalama yakın geçiş mesafesi | 38.011,398 km |

| Standart sapma | 1,0954 km |

| En küçük mesafe | 38.007,976 km |

| En büyük mesafe | 38.015,268 km |

| JPL nominal mesafesinden ortalama farkı | −0,062 km |

| Kovaryans göreli sapması | 0,07215 |

| JPL 3σ aralığı dışındaki örnek sayısı | 3 |

| En büyük mutlak zaman farkı | 0,127 saniye |

| Örnek başına ortalama hesaplama süresi | 0,0944 saniye |



Monte Carlo dağılımının ortalaması JPL nominal mesafesinden yaklaşık 62 metre farklıdır.



Standart sapmanın yaklaşık 1,095 km bulunması, JPL'in yaklaşık 1,093 km düzeyindeki mesafe belirsizliğiyle uyumludur.



1000 örnekten üçünün 3σ aralığı dışında kalması, normal dağılıma yakın bir örnekleme için istatistiksel olarak makul bir sonuçtur.



Simülasyon sonuçları `data/processed/mc_1000.csv` dosyasına kaydedilmiştir.



## 3. Genel Sayısal Sonuç Tablosu



| Test | Ölçülen değer | Doğrulama durumu |

|---|---:|---|

| T1 – ASSIST örneği | 98,47 m konum farkı | Başarılı |

| T2 – En yakın yaklaşma mesafesi | 38.011,325 km | JPL 3σ bandında |

| T2 – En yakın yaklaşma zamanı | JD 2462240.4070919314 | Referansla uyumlu |

| T2 – En büyük konum farkı | 0,957 km | Kaydedildi |

| T3 – Ana epoch konum farkı | 0,038385 km | Başarılı |

| T3 – Kovaryans epoch konum farkı | 0,001380 km | Başarılı |

| T4 – Ortalama yakın geçiş mesafesi | 38.011,398 km | Referansla uyumlu |

| T4 – Mesafe standart sapması | 1,0954 km | Referansla uyumlu |

| T4 – Kovaryans göreli sapması | 0,07215 | 0,12 sınırının altında |



## 4. Kasıtlı Hata ve Hassasiyet Deneyleri



### 4.1. Yerçekimsel Olmayan İvmelerin Kapatılması



A1 ve A2 parametreleri sıfırlanarak yörünge yayılımı tekrarlanmıştır.



Normal modelde en yakın yaklaşma mesafesi 38.011,325 km iken yerçekimsel olmayan ivmeler kapatıldığında 38.013,030 km bulunmuştur.



Aradaki fark yaklaşık **1,705 km** olmuştur.



Bu deney, küçük yerçekimsel olmayan ivmelerin yıllar içerisinde yörünge üzerinde ölçülebilir etkiler oluşturabildiğini göstermektedir.



A1 ve A2 birlikte kapatıldığı için fark yalnızca Yarkovsky etkisine atfedilmemiştir.



### 4.2. Başlangıç Zamanının Kaydırılması



Başlangıç zamanı kasıtlı olarak 69,184 saniye ileri kaydırılmıştır.



Bu durumda en yakın yaklaşma mesafesi 39.876,543 km olarak hesaplanmıştır.



Normal modele göre fark yaklaşık **1.865,218 km** olmuştur.



Bu deney, başlangıç zamanının yanlış tanımlanmasının yakın geçiş hesabını önemli ölçüde değiştirebildiğini göstermiştir. Deney, tam bir UTC–TDB dönüşümü değil, kontrollü bir zaman tutarsızlığı testidir.



### 4.3. Koordinat Dönüşüm Hataları



Koordinat dönüşümünün önemini incelemek amacıyla üç kasıtlı hata deneyi gerçekleştirilmiştir.



| Kasıtlı hata | Konum farkı |

|---|---:|

| Ekliptik–ekvatoral döndürmesinin kaldırılması | 58.591.439 km |

| Güneş'in kütle merkezli konumunun eklenmemesi | 1.340.571 km |

| Derece–radyan dönüşümünün yapılmaması | 295.687.541 km |



Bu sonuçlar, referans merkezi, koordinat eksenleri ve açı birimlerinin yanlış kullanılmasının çok büyük hesaplama farkları oluşturabileceğini göstermektedir.



## 5. Grafikler



### Şekil 1 – ASSIST ve JPL Horizons Karşılaştırması



![ASSIST ve JPL Horizons konum farkı](t2_konum_farki.png)



**Şekil 1.** Apophis'in 2029 Dünya yakın geçişinden önce ve sonra ASSIST ile JPL Horizons arasında hesaplanan konum farkının zamana bağlı değişimi. Kırmızı kesikli çizgi yakın geçiş anını göstermektedir.



Yakın geçiş sonrasında konum farkının büyüdüğü gözlenmektedir.



### Şekil 2 – Monte Carlo Yakın Geçiş Mesafe Dağılımı



![Monte Carlo mesafe dağılımı](t4_monte_carlo.png)



**Şekil 2.** JPL kovaryans matrisinden üretilen 1000 olası Apophis yörüngesinin 2029 yakın geçiş mesafelerinin histogramı.



Kırmızı çizgi JPL nominal mesafesini, yeşil çizgiler yaklaşık 3σ belirsizlik sınırlarını göstermektedir.



Dağılımın merkezi JPL nominal değerine oldukça yakındır.



## 6. Karşılaşılan Teknik Sorunlar ve Çözümleri



Çalışma sırasında çeşitli teknik problemlerle karşılaşılmıştır.



**Python sözdizimi ve girinti hataları:** `propagate.py` dosyasında önceki düzenlemelerden kalan satırlar nedeniyle `SyntaxError` ve `IndentationError` hataları oluşmuştur. Kaynak dosyanın içeriği kontrol edilerek bu problemler giderilmiştir.



**Notebook değişken ve hücre sırası sorunları:** Bazı hesaplamalarda önceki hücrelerde tanımlanması gereken değişkenlerin bulunmadığı görülmüştür. Hücrelerin bağımlılık sırası yeniden düzenlenmiştir.



**Eski fonksiyon sürümlerinin yüklenmesi:** Python modülünün bellekte tutulan sürümü ile diskte kayıtlı dosya karşılaştırılmış, gerektiğinde güncel fonksiyon yeniden yüklenmiştir.



**Monte Carlo örnekleme hücreleri:** Kod düzenleme sırasında oluşan sözdizimi hataları temiz bir notebook hazırlanarak giderilmiştir.



**Grafiklerin rapora eklenmesi:** T2 ve T4 grafikleri PNG formatında `docs` klasörüne kaydedilmiş ve Markdown raporuna bağlanmıştır.



Bu sorunların çözülmesi, hesaplama sürecinin daha düzenli ve tekrarlanabilir hâle getirilmesine katkı sağlamıştır.



## 7. Tekrarlanabilirlik ve Proje Dosyaları



Çalışmada kullanılan ham NASA/JPL verileri tarih bilgisi içeren dosya adlarıyla saklanmıştır.



Tekrar kullanılan hesaplama fonksiyonları `src` klasöründe, hesaplamaların uygulandığı notebook'lar ise `notebooks` klasöründe tutulmuştur.



Monte Carlo için rastgele sayı tohumu 42 olarak belirlenmiştir.



Temel proje dosyaları:



- `src/ephem.py` – JPL efemerisinin yüklenmesi

- `src/propagate.py` – Yörünge yayılımı ve en yakın yaklaşma hesabı

- `src/convert.py` – Koordinat dönüşümü

- `notebooks/01_T1_assist_ornek.ipynb` – ASSIST örnek testi

- `notebooks/02_T2_horizons.ipynb` – Horizons karşılaştırması

- `notebooks/03_T3_donusum.ipynb` – Koordinat dönüşümü

- `notebooks/04_T4_monte_carlo_temiz.ipynb` – Monte Carlo analizi

- `data/processed/mc_1000.csv` – 1000 yörüngenin sayısal sonuçları



Bütün notebook'lar (`00_veri_indirme` hariç) 22 Aralık 2026'da temiz bir Linux ortamında baştan çalıştırıldı ve bu rapordaki sonuçlar aynı çıktı. Tek belirgin fark T1'de: konum farkı Mac'te 98,47 m, Linux'ta 28,17 m. İkisi de 1 km ölçütünün çok altında.



## 8. Genel Sonuç ve Değerlendirme



Bu çalışmada Apophis'in 2029 Dünya yakın geçişinin sayısal olarak incelenmesi için gerekli hesaplama altyapısı oluşturulmuş ve dört doğrulama testi gerçekleştirilmiştir.



ASSIST örnek testi, yörünge yayılımı, koordinat dönüşümü ve Monte Carlo analizinde elde edilen sonuçlar, kullanılan NASA/JPL referansları ve belirlenen doğrulama ölçütleriyle uyumlu bulunmuştur.



Özellikle 1000 örneklik Monte Carlo analizinde elde edilen 38.011,398 km ortalama ve 1,0954 km standart sapma, yakın geçiş mesafesindeki belirsizliğin sayısal olarak temsil edilebildiğini göstermektedir.



Bununla birlikte elde edilen sonuçlar, gelecekteki bütün dinamik model ve belirsizlik kaynaklarının tamamen doğrulandığı anlamına gelmemektedir.



**Sonuç olarak, hesaplama altyapısı B-plane koordinatlarının ve rezonans keyhole bölgelerinin inceleneceği sonraki aşama için uygun bir başlangıç sağlamaktadır.**



Sonraki adımlar (B-plane ve keyhole, Yarkovsky ve itme, etkiler) bu altyapıyı kullanıyor: [Adım 2](adim2_rapor.md), [Adım 3](adim3_rapor.md), [Adım 4](adim4_rapor.md).

