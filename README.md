Akciğer Kanseri Teşhisi İçin Derin Öğrenme Tabanlı Sınıflandırma
Bu çalışma, tıbbi görüntü verileri üzerinden akciğer kanseri teşhisi sürecini otomatize etmek ve doğruluk payını artırmak amacıyla geliştirilmiştir. Proje, derin öğrenme tekniklerini kullanıcı dostu bir arayüzle birleştirerek uçtan uca bir çözüm sunar.

Model Mimarileri ve Yaklaşım

Sınıflandırma performansını en üst düzeye çıkarmak için iki farklı evrişimli sinir ağı mimarisi kullanılmıştır:

DenseNet121: Katmanlar arası yoğun bağlantılar sayesinde düşük parametre sayısıyla karmaşık özellikleri başarıyla analiz eder.

EfficientNetB3: Ölçeklendirme katsayıları sayesinde hesaplama maliyetini düşük tutarken yüksek sınıflandırma başarısı sergiler.

İnteraktif Kullanıcı Arayüzü

Eğitilen modellerin pratik kullanımını sağlamak amacıyla Streamlit kütüphanesi kullanılarak bir web arayüzü geliştirilmiştir. app.py dosyası üzerinden erişilebilen bu arayüz; kullanıcıların tıbbi görüntüleri sisteme yüklemesine, modelleri seçmesine ve anlık teşhis sonuçlarını görselleştirmesine olanak tanır.

Teknik Uygulama Detayları

Proje mimarisi şu temel aşamalardan oluşmaktadır:

Veri seti ön işleme ve boyutlandırma süreçleri.

Transfer öğrenme stratejisi ile model eğitimi ve ağırlık optimizasyonu.

Streamlit tabanlı dinamik ve tepkisel arayüz tasarımı.

Model performans metriklerinin (Accuracy, Loss, Confusion Matrix) analizi.

Çalıştırma Talimatları

Sistemi yerel makinenizde başlatmak için bağımlılıkları yükledikten sonra terminal üzerinden aşağıdaki komutu çalıştırmanız yeterlidir:

streamlit run app.py
