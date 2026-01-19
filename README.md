Akciğer Kanseri Teşhisi İçin Derin Öğrenme Tabanlı Sınıflandırma
Bu proje, tıbbi görüntüleme verilerini analiz ederek akciğer kanserinin erken teşhisine yardımcı olmak amacıyla geliştirilmiş bir bilgisayarlı görü çalışmasıdır. Proje kapsamında modern evrişimli sinir ağı (CNN) mimarileri kullanılarak yüksek hassasiyetli bir sınıflandırma sistemi hedeflenmiştir.

Model Mimarileri ve Yaklaşım

Çalışmada transfer öğrenme (transfer learning) stratejisi izlenerek iki güçlü mimari üzerinde yoğunlaşılmıştır:

DenseNet121: Özelliklerin yeniden kullanımını optimize eden ve gradyan akışını güçlendiren yoğun bağlantı yapısı sayesinde derin katmanlarda etkili öğrenme sağlar.

EfficientNetB3: Bileşik ölçeklendirme yöntemi ile parametre verimliliği ve performans arasında optimum denge kurarak tıbbi görüntü analizinde yüksek doğruluk sunar.

Teknik Özellikler

Proje geliştirme sürecinde aşağıdaki teknik aşamalar uygulanmıştır:

Görüntü ön işleme ve kontrast iyileştirme teknikleri.

Veri setindeki dengesizliği gidermek adına veri artırma (data augmentation) yöntemleri.

TensorFlow ve Keras kütüphaneleri kullanılarak model eğitimi ve hiperparametre optimizasyonu.

Doğruluk, hassasiyet, geri çağırma ve F1 skoru üzerinden kapsamlı performans değerlendirmesi.

Kurulum ve Kullanım

Projenin yerel ortamda çalıştırılması için gerekli kütüphaneler requirements.txt dosyasında tanımlanmıştır. Depoyu klonladıktan sonra ilgili bağımlılıkları yükleyerek eğitim veya test scriptlerini çalıştırabilirsiniz.
