
# Test Sonuçları Raporu

## 1. Genel Bilgiler

- Proje: Kısa Video İçeriklerine Maruz Kalmanın Prospektif Bellek Performansı Üzerindeki Etkisinin İncelenmesi
- Test aracı: Pytest
- Programlama dili: Python
- Test dosyası: tests/test_pm_analiz.py
- Çalıştırma komutu: `py -m pytest -v`
- Test sayısı: 6

## 2. Test Sonuçları

| No | Test senaryosu | Beklenen sonuç | Gerçekleşen sonuç | Durum |
|---|---|---|---|---|
| 1 | CSV dosyasını yükleme | Dosyanın okunması | Dosya başarıyla yüklendi. | PASSED |
| 2 | Olmayan dosyayı kontrol etme | FileNotFoundError | Beklenen hata yakalandı. | PASSED |
| 3 | Eksik sütun kontrolü | ValueError | Eksik sütun hatası yakalandı. | PASSED |
| 4 | PM verilerini filtreleme | Yalnızca PM kayıtlarının kalması | PM kayıtları doğru filtrelendi. | PASSED |
| 5 | Pre-post verilerini eşleştirme | Ölçümlerin katılımcı bazında eşleşmesi | Ön test ve son test verileri eşleştirildi. | PASSED |
| 6 | Performans değişimini hesaplama | Değişimin 0.10 olması | Değişim değeri doğru hesaplandı. | PASSED |

## 3. Genel Değerlendirme

Projede hazırlanan altı test senaryosunun tamamı başarılı olmuştur.

Testler sonucunda veri yükleme, hata kontrolü, veri filtreleme, ölçüm eşleştirme ve performans değişimi hesaplama işlemlerinin beklenen şekilde çalıştığı doğrulanmıştır.

Pytest kullanılarak gerçekleştirilen otomatik testler, proje kodunun temel işlevlerinin kontrol edilmesini ve olası hataların erken tespit edilmesini sağlamaktadır.

## 4. Sonuç

Uygulanan testler, proje kapsamında kullanılan temel veri işleme fonksiyonlarının doğruluğunu kontrol etmiştir. Gelecekte projeye yeni özellikler eklendiğinde aynı testler yeniden çalıştırılarak mevcut işlevlerin korunup korunmadığı kontrol edilebilir.

## 5. Test Çalıştırma Kanıtı

Aşağıdaki ekran görüntüsü, altı test senaryosunun Pytest aracılığıyla başarıyla çalıştırıldığını göstermektedir.

![Pytest test sonuçları](test-sonuclari.png)

## 6. GitHub Actions ile Otomatik Test Kanıtı

Testler GitHub Actions aracılığıyla bulut ortamında da çalıştırılmıştır.

Otomatik test sonucunda altı test senaryosunun tamamı başarılı olmuştur.

![GitHub Actions test sonuçları](github-actions-sonuclari.png)