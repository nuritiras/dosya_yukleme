
---

# 📚 Ders Materyali Paylaşım Uygulaması (materyal_app)

Bu proje, Django framework'ü kullanılarak geliştirilmiş, eğitim ortamlarında (laboratuvar vb.) öğretmen ve öğrencilerin ders materyallerini, kapak resimleri ve ek dosyalarıyla birlikte paylaşabilmesini sağlayan bir web uygulamasıdır. 

Proje; **ImageField**, **FileField**, **ModelForm** kullanımı ve **Media** ayarlarının yapılandırılmasını uygulamalı olarak göstermektedir.

## 🚀 Özellikler
* **Materyal Yükleme:** Başlık, açıklama, kapak resmi ve dosya içeren yeni içerikler ekleme.
* **Dinamik Listeleme:** Yüklenen materyalleri tarihe göre sıralı bir şekilde görüntüleme.
* **Resim Önizleme:** `kapak_resmi.url` ile yüklenen görsellerin web sayfasında gösterilmesi.
* **Dosya İndirme:** Yüklenen PDF, ZIP veya kod dosyalarının güvenli bir şekilde sunulması.

## 🛠️ Kurulum ve Çalıştırma

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin:

### 1. Gereksinimler
Django'nun resim işleme yeteneklerini kullanabilmesi için `Pillow` kütüphanesinin yüklü olması gerekir.

```bash
pip install django
pip install Pillow
```

### 2. Veritabanı Yapılandırması
Modelleri veritabanına yansıtmak için migration komutlarını çalıştırın:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Uygulamayı Başlatın
Geliştirme sunucusunu çalıştırarak tarayıcınızdan erişebilirsiniz:

```bash
python manage.py runserver
```
Uygulamaya varsayılan olarak `http://127.0.0.1:8000/` adresinden ulaşabilirsiniz.

---

## 📂 Proje Yapısı ve Önemli Detaylar

### Medya Ayarları (settings.py)
Yüklenen dosyaların sunucu üzerinde depolanacağı klasör ve erişim URL'si şu şekilde tanımlanmıştır:
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### Veritabanı Modeli
`DersMateryali` modeli, dosyaları tarihe göre klasörleyerek (`upload_to`) düzenli bir depolama sağlar.

### Önemli Not: `enctype` Parametresi
Dosya yükleme formlarında (HTML), dosyaların sunucuya doğru bir şekilde iletilmesi için `<form>` etiketinde `enctype="multipart/form-data"` kullanımı zorunludur.

---

## 📸 Ekran Görüntüsü Yapısı
Uygulama temel olarak iki ana sayfadan oluşur:
1.  **Liste Sayfası (`/`):** Tüm materyallerin kart tasarımıyla sergilendiği alan.
   <img width="838" height="884" alt="Ekran Resmi 2026-03-24 21 39 41" src="https://github.com/user-attachments/assets/a3612660-4bc4-4af2-a143-ddb2729b8408" />
   
3.  **Yükleme Sayfası (`/yukle/`):** Yeni materyal girişinin yapıldığı form alanı.
  <img width="838" height="884" alt="Ekran Resmi 2026-03-24 21 39 52" src="https://github.com/user-attachments/assets/53604069-3221-4268-a30b-91f1d4479131" />

## 📝 Lisans
Bu proje eğitim amaçlı hazırlanmıştır ve özgürce geliştirilmeye açıktır.

---
**Geliştiren:** Nuri Tıraş & Öğrencileri 🎓
