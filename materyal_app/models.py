from django.db import models

class DersMateryali(models.Model):
    baslik = models.CharField(max_length=200, verbose_name="Materyal Başlığı")
    aciklama = models.TextField(verbose_name="Açıklama", blank=True)
    # Kapak resmi (Örn: projenin ekran görüntüsü)
    kapak_resmi = models.ImageField(upload_to='kapaklar/%Y/%m/', verbose_name="Kapak Resmi", null=True, blank=True)
    # Asıl dosya (Örn: PDF, ZIP veya Python scripti)
    dosya = models.FileField(upload_to='belgeler/', verbose_name="Ders Dosyası")
    yuklenme_tarihi = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.baslik
