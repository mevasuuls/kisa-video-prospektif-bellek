
# Test Planı

## 1. Amaç

Bu test planının amacı, kısa video ve prospektif bellek araştırmasında kullanılan Python veri analiz kodunun temel işlevlerinin doğruluğunu kontrol etmektir.

## 2. Kullanılan Test Aracı

Projede Python programlama dili için geliştirilmiş Pytest test otomasyonu aracı kullanılmıştır.

Pytest ile test fonksiyonları oluşturulabilir, beklenen sonuçlar kontrol edilebilir ve testler otomatik olarak çalıştırılabilir.

## 3. Test Yaklaşımı

Projede temel olarak birim testi (Unit Testing) yaklaşımı uygulanmıştır.

Veri yükleme, veri filtreleme, ön test-son test eşleştirme ve performans değişimi hesaplama fonksiyonları ayrı ayrı test edilmiştir.

Testlerde örnek ve yapay veriler kullanılmıştır. Böylece testlerin çalışması için gerçek araştırma veri setine ihtiyaç duyulmamaktadır.

## 4. Test Ortamı

- İşletim sistemi: Windows
- Programlama dili: Python
- Test aracı: Pytest
- Test dosyası: tests/test_pm_analiz.py
- Test komutu: py -m pytest -v

## 5. Test Senaryoları

| No | Test senaryosu | Beklenen sonuç |
|---|---|---|
| 1 | CSV dosyasının yüklenmesi | Dosya başarıyla okunmalıdır. |
| 2 | Olmayan CSV dosyasının yüklenmesi | FileNotFoundError hatası oluşmalıdır. |
| 3 | Eksik sütun içeren CSV dosyası | ValueError hatası oluşmalıdır. |
| 4 | PM verilerinin filtrelenmesi | Yalnızca PM görevleri kalmalıdır. |
| 5 | Pre-post ölçümlerinin eşleştirilmesi | Katılımcıların ön test ve son test verileri eşleşmelidir. |
| 6 | Performans değişiminin hesaplanması | Son testten ön test çıkarılarak doğru değişim hesaplanmalıdır. |

## 6. Testlerin Çalıştırılması

Testler proje ana dizininde aşağıdaki komutla çalıştırılır:

```powershell
py -m pytest -v
```

Pytest çıktısında PASSED ifadesi, ilgili test senaryosunun başarıyla tamamlandığını belirtir.

## 7. Değerlendirme

Hazırlanan testler, veri analiz sürecinde kullanılan temel fonksiyonların beklenen girdiler karşısında doğru çıktılar üretip üretmediğini kontrol etmektedir.

Bu testler sayesinde hatalı dosya yolu, eksik sütun, yanlış filtreleme ve hatalı hesaplama gibi durumların erken tespit edilmesi amaçlanmıştır.
