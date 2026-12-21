# kisa-video-prospektif-bellek
# Kısa Video İçeriklerine Maruz Kalmanın Prospektif Bellek Performansı Üzerindeki Etkisinin İncelenmesi

## 1. Proje Hakkında

Bu proje, kısa video içeriklerine maruz kalmanın prospektif bellek performansı üzerindeki etkisini incelemektedir.

Araştırma kapsamında daha önce gerçekleştirilmiş bir deneyden elde edilen açık veri seti kullanılarak ikincil veri analizi yapılmıştır. Katılımcıların farklı kesinti koşulları öncesinde ve sonrasında gösterdikleri prospektif bellek performansları karşılaştırılmıştır.

Çalışmada dört deney koşulu ele alınmıştır:

- Rest
- TikTok
- YouTube
- Twitter

Araştırmanın temel amacı, bu koşullara göre prospektif bellek performansındaki değişimleri incelemektir.

## 2. Kullanılan Teknolojiler

Projede aşağıdaki araç ve kütüphanelerden yararlanılmıştır:

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Veri analizi ve programlama |
| Pandas | Veri okuma, düzenleme ve filtreleme |
| SciPy | İstatistiksel testler |
| Statsmodels | Çoklu karşılaştırmalarda p değeri düzeltmesi |
| Matplotlib | Grafik oluşturma |
| Pytest | Otomatik yazılım testleri |
| Google Colab | Bulut ortamında kod çalıştırma |
| Git ve GitHub | Sürüm kontrolü ve proje paylaşımı |

## 3. Proje Klasör Yapısı

```text
kisa-video-prospektif-bellek/
│
├── analysis/
│   ├── pm_on_analiz.py
│   ├── sonuclar.md
│   └── grafikler/
│
├── data/
│   └── raw/
│
├── docs/
│   ├── plan.md
│   └── literatur-taramasi.md
│
├── tests/
│   └── test_pm_analiz.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 4. Veri Seti

Araştırmada Stuttgart Üniversitesi DaRUS veri havuzunda yayımlanan veri setinden yararlanılmıştır.

Veri setinin DOI adresi:

https://doi.org/10.18419/DARUS-3327

Analizde kullanılan `acc.csv` dosyası aşağıdaki sütunları içermektedir:

- `folder_id`: Katılımcı kodu
- `task`: Görev türü (PM veya LD)
- `interrupt`: Deney koşulu
- `measure`: Ölçüm zamanı (pre veya post)
- `accuracy`: Doğruluk değeri

Ham veri dosyası, lisans ve paylaşım koşulları nedeniyle GitHub deposuna eklenmemiştir. Analizi çalıştırmak isteyen kullanıcıların veri setini kaynak adresinden edinerek belirtilen klasöre yerleştirmesi gerekir.

Dosyanın beklenen konumu:

```text
data/raw/data/acc.csv
```

## 5. Kurulum

Projeyi bilgisayarınıza indirdikten sonra proje ana dizininde terminal açınız.

Gerekli Python kütüphanelerini yüklemek için:

```powershell
py -m pip install -r requirements.txt
```

## 6. Analizin Çalıştırılması

`acc.csv` dosyasını belirtilen klasöre yerleştirdikten sonra aşağıdaki komutla analiz başlatılabilir:

```powershell
py analysis/pm_on_analiz.py
```

Analiz programı verileri yükler, PM görevlerini filtreler, ön test ve son test ölçümlerini eşleştirir ve performans değişimini hesaplar.

Ayrıca betimsel istatistikler ve uygun istatistiksel karşılaştırmalar gerçekleştirilir. Grafikler `analysis/grafikler/` klasörüne kaydedilir.

## 7. Test Otomasyonu

Projede yazılım işlevlerinin doğruluğunu kontrol etmek amacıyla Pytest kullanılmıştır.

Testleri çalıştırmak için:

```powershell
py -m pytest -v
```

Projede aşağıdaki altı test senaryosu bulunmaktadır:

1. CSV dosyasının başarıyla yüklenmesi.
2. Olmayan dosya için hata kontrolü.
3. Eksik sütunların kontrol edilmesi.
4. PM verilerinin filtrelenmesi.
5. Ön test ve son test verilerinin eşleştirilmesi.
6. Performans değişiminin doğru hesaplanması.

Testlerde PASSED sonucu, ilgili test senaryosunun başarıyla tamamlandığını ifade eder.

## 8. Analiz Bulguları

Analiz sonucunda dört deney koşulundaki PM performans değişimleri karşılaştırılmıştır.

Betimsel sonuçlara göre ortalama değişimler şöyledir:

| Deney koşulu | Ortalama değişim |
|---|---:|
| Rest | +4,72 yüzde puan |
| TikTok | -31,42 yüzde puan |
| YouTube | -0,05 yüzde puan |
| Twitter | +11,06 yüzde puan |

Gruplar arasındaki karşılaştırmalarda Kruskal-Wallis ve Alexander-Govern testlerinden yararlanılmıştır. İkili karşılaştırmalarda Mann-Whitney U testi ve Holm düzeltmesi uygulanmıştır.

Bulgular, TikTok koşulunda PM performansında belirgin bir düşüş olduğunu göstermektedir. Ancak bu sonuç tek başına kısa video formatının etkisini bağlam değişiminden veya diğer koşullardan ayırmamaktadır.

Ayrıntılı analiz ve grafikler `analysis/sonuclar.md` dosyasında bulunmaktadır.


## 9. Akademik Kaynaklar ve Veri Seti

### 9.1. Bilimsel Makaleler

**[1] Chiossi et al. (2023)**

Chiossi, F., Haliburton, L., Ou, C., Butz, A., & Schmidt, A. (2023). Short-Form Videos Degrade Our Capacity to Retain Intentions: Effect of Context Switching On Prospective Memory. *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*.

- DOI: https://doi.org/10.1145/3544548.3580778
- Tam metin: https://dl.acm.org/doi/full/10.1145/3544548.3580778

**[2] Matos et al. (2020)**

Matos, P., Pereira, D. R., Albuquerque, P. B., & Santos, F. H. (2020). How Does Performing Demanding Activities Influence Prospective Memory? A Systematic Review. *Advances in Cognitive Psychology, 16*(3), 268–290.

- DOI: https://doi.org/10.5709/acp-0302-0
- Tam metin: https://pmc.ncbi.nlm.nih.gov/articles/PMC7594016/

**[3] Zhai et al. (2026)**

Zhai, K., Guo, Y., & Wang, L. (2026). The Influence of Short-Video Usage on Prospective Memory Under Different Cue Type Conditions. *Behavioral Sciences, 16*(6), 904.

- DOI: https://doi.org/10.3390/bs16060904
- Tam metin: https://www.mdpi.com/2076-328X/16/6/904

### 9.2. Araştırmada Kullanılan Veri Seti

**[4] Chiossi et al. (2024)**

Chiossi, F., Haliburton, L., Ou, C., Butz, A., & Schmidt, A. (2024). Dataset for "Short-Form Videos Degrade Our Capacity to Retain Intentions: Effect of Context Switching On Prospective Memory". DaRUS, Version 1.0.

- DOI: https://doi.org/10.18419/DARUS-3327
- Veri seti: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-3327

Ham veri seti GitHub deposunda paylaşılmamaktadır. Veri seti, belirtilen kaynak üzerinden edinilebilir.


## 10. Proje Amacı

Bu proje, kısa video akışları ve farklı kesinti koşulları ile prospektif bellek performansı arasındaki ilişkiyi mevcut deneysel veriler üzerinden incelemeyi; veri analizi, istatistiksel değerlendirme ve yazılım test otomasyonu süreçlerini bir arada uygulamayı amaçlamaktadır.

Ogrenci Bilgileri:
Meva Su ULUSAL-360125036-su.ulusal@marun.edu.tr
