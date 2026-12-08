# Randevu Takip Sistemi

## Proje Hakkında
Bu proje, sağlıklı yaşam kompleksi için Python kullanılarak geliştirilmiş terminal tabanlı bir randevu takip sistemidir.

Program ile müşterilerin randevuları eklenebilir, listelenebilir, aranabilir, iptal edilebilir ve tamamlandı olarak işaretlenebilir.

## Özellikler
- Randevu ekleme
- Randevuları listeleme
- Müşteri adına göre randevu arama
- Randevu iptal etme
- Randevuyu tamamlandı olarak işaretleme
- Toplam gelir ve kâr hesaplama
- NumPy ile ortalama hizmet ücreti hesaplama
- Pandas ile hizmet türlerine göre raporlama
- JSON dosyası ile verileri saklama
- Aynı tarih ve saat aralığında aktif randevu çakışmasını önleme

## Kullanılan Teknolojiler
- Python
- NumPy
- Pandas
- JSON

## Hizmetler ve Ücretler

| Hizmet | Ücret |
|---|---:|
| Masaj | 500 TL |
| Cilt Bakımı | 700 TL |
| Fizik Tedavi | 600 TL |
| Spa | 800 TL |

Kâr hesaplamasında örnek maliyetler kullanılmıştır. Maliyetler hizmet ücretinin %50'si olarak belirlenmiştir.

## Kurulum

Öncelikle Python bilgisayarınızda kurulu olmalıdır.

Gerekli kütüphaneleri yüklemek için terminale şu komut yazılır:

```bash
python -m pip install numpy pandas
```

## Programı Çalıştırma

Proje klasöründe terminal açılır ve şu komut çalıştırılır:

```bash
python main.py
```

## Dosyalar
- `main.py`: Programın Python kodları.
- `randevular.json`: Randevu bilgilerinin saklandığı dosya.
- `requirements.txt`: Gerekli Python kütüphaneleri.

## Örnek Kayıtlar
Program ilk çalıştırıldığında en az 20 örnek randevu kaydı oluşturur.

## Geliştirici
İleri Yazılım Teknikleri dersi kapsamında hazırlanmıştır.