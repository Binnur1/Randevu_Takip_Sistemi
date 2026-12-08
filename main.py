
import json
import os
from datetime import datetime, timedelta
import numpy as np
import pandas as pd

JSON_DOSYASI = "randevular.json"

hizmetler = {
    "1": {"ad": "Masaj", "fiyat": 500, "maliyet": 250},
    "2": {"ad": "Cilt Bakimi", "fiyat": 700, "maliyet": 350},
    "3": {"ad": "Fizik Tedavi", "fiyat": 600, "maliyet": 300},
    "4": {"ad": "Spa", "fiyat": 800, "maliyet": 400}
}

randevular = []


class Randevu:
    def __init__(self, ad, tarih, saat, hizmet, fiyat, maliyet, durum="Aktif"):
        self.ad = ad
        self.tarih = tarih
        self.saat = saat
        self.hizmet = hizmet
        self.fiyat = fiyat
        self.maliyet = maliyet
        self.durum = durum

    def sozluk(self):
        return vars(self)


class StandartRandevu(Randevu):
    pass


def json_kaydet():
    with open(JSON_DOSYASI, "w", encoding="utf-8") as dosya:
        json.dump([r.sozluk() for r in randevular], dosya, ensure_ascii=False, indent=4)


def json_yukle():
    global randevular

    if not os.path.exists(JSON_DOSYASI):
        ornek_kayit_olustur()
        json_kaydet()
        return

    try:
        with open(JSON_DOSYASI, "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)

        randevular = [
            StandartRandevu(
                v["ad"], v["tarih"], v["saat"], v["hizmet"],
                v["fiyat"], v.get("maliyet", 0), v.get("durum", "Aktif")
            )
            for v in veriler
        ]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        print("JSON dosyasi okunamadi.")
        randevular = []


def ornek_kayit_olustur():
    isimler = [
        "Ahmet Yilmaz", "Ayse Demir", "Mehmet Kaya", "Fatma Celik",
        "Ali Yildiz", "Zeynep Acar", "Mustafa Sahin", "Elif Kurt",
        "Emre Arslan", "Merve Dogan", "Can Ozdemir", "Ece Polat",
        "Burak Koc", "Deniz Aslan", "Selin Yavuz", "Onur Gunes",
        "Seda Aksoy", "Murat Tas", "Buse Kaplan", "Kerem Eren"
    ]

    liste = list(hizmetler.values())
    bugun = datetime.now().date()

    for i, isim in enumerate(isimler):
        gun = bugun - timedelta(days=20 - i) if i < 10 else bugun + timedelta(days=i - 9)
        h = liste[i % len(liste)]
        durum = "Tamamlandi" if i < 10 else "Aktif"

        randevular.append(StandartRandevu(
            isim, gun.strftime("%d.%m.%Y"),
            f"{9 + i % 8:02d}:00", h["ad"],
            h["fiyat"], h["maliyet"], durum
        ))


def menu_goster():
    print("\n====== RANDEVU TAKIP SISTEMI ======")
    print("1 - Randevu Ekle")
    print("2 - Randevulari Listele")
    print("3 - Randevu Ara")
    print("4 - Randevu Iptal Et")
    print("5 - Randevuyu Tamamla")
    print("6 - Gelir ve Kar Hesapla")
    print("7 - NumPy Ortalama Ucret")
    print("8 - Pandas Hizmet Raporu")
    print("0 - Cikis")


def tarih_saat_kontrol(tarih, saat):
    return datetime.strptime(tarih + " " + saat, "%d.%m.%Y %H:%M")


def cakisma_kontrol(tarih, saat):
    baslangic = tarih_saat_kontrol(tarih, saat)
    bitis = baslangic + timedelta(hours=1)

    for r in randevular:
        if r.durum == "Aktif":
            mevcut = tarih_saat_kontrol(r.tarih, r.saat)
            if baslangic < mevcut + timedelta(hours=1) and mevcut < bitis:
                return True
    return False


def randevu_ekle():
    print("\nRANDEVU EKLE")

    try:
        ad = input("Musteri adi: ").strip()
        if not ad:
            print("Musteri adi bos birakilamaz.")
            return

        tarih = input("Tarih (GG.AA.YYYY): ").strip()
        saat = input("Saat (SS:DD): ").strip()

        randevu_zamani = tarih_saat_kontrol(tarih, saat)

        if randevu_zamani < datetime.now():
            print("Gecmis tarih veya saate randevu verilemez.")
            return

        if randevu_zamani.hour < 9 or randevu_zamani.hour >= 18:
            print("Randevular 09:00 ile 18:00 arasinda olmalidir.")
            return

        if cakisma_kontrol(tarih, saat):
            print("Bu saat araliginda aktif bir randevu var!")
            return

        for no, h in hizmetler.items():
            print(no, "-", h["ad"], "-", h["fiyat"], "TL")

        secim = input("Hizmet seciniz: ")
        if secim not in hizmetler:
            print("Gecersiz hizmet secimi!")
            return

        h = hizmetler[secim]
        randevular.append(StandartRandevu(
            ad, tarih, saat, h["ad"], h["fiyat"], h["maliyet"]
        ))
        json_kaydet()
        print("Randevu basariyla eklendi!")

    except ValueError:
        print("Tarih veya saat formati hatali!")


def randevulari_listele():
    print("\nRANDEVU LISTESI")

    if not randevular:
        print("Kayitli randevu yok.")
        return

    for i, r in enumerate(randevular, 1):
        print(f"\nRandevu No: {i}")
        print("Musteri:", r.ad)
        print("Tarih:", r.tarih)
        print("Saat:", r.saat)
        print("Hizmet:", r.hizmet)
        print("Fiyat:", r.fiyat, "TL")
        print("Durum:", r.durum)


def randevu_ara():
    aranan = input("Aranacak musteri adi: ").strip().casefold()
    bulundu = False

    for r in randevular:
        if aranan and aranan in r.ad.casefold():
            print("\nMusteri:", r.ad, "| Tarih:", r.tarih)
            print("Saat:", r.saat, "| Hizmet:", r.hizmet)
            print("Fiyat:", r.fiyat, "TL | Durum:", r.durum)
            bulundu = True

    if not bulundu:
        print("Randevu bulunamadi.")


def randevu_iptal_et():
    randevulari_listele()

    try:
        no = int(input("\nIptal edilecek randevu numarasi: "))
        if 1 <= no <= len(randevular):
            silinen = randevular.pop(no - 1)
            json_kaydet()
            print(silinen.ad, "isimli musterinin randevusu iptal edildi.")
        else:
            print("Gecersiz randevu numarasi!")
    except ValueError:
        print("Lutfen sayi giriniz!")


def randevu_tamamla():
    randevulari_listele()

    try:
        no = int(input("\nTamamlanan randevu numarasi: "))
        if 1 <= no <= len(randevular):
            r = randevular[no - 1]
            if r.durum == "Aktif":
                r.durum = "Tamamlandi"
                json_kaydet()
                print("Randevu tamamlandi!")
            else:
                print("Bu randevu zaten tamamlanmis.")
        else:
            print("Gecersiz numara!")
    except ValueError:
        print("Lutfen sayi giriniz!")


def gelir_kar_hesapla():
    tamamlananlar = [r for r in randevular if r.durum == "Tamamlandi"]

    if not tamamlananlar:
        print("Tamamlanmis randevu yok.")
        return

    gelir = sum(r.fiyat for r in tamamlananlar)
    maliyet = sum(r.maliyet for r in tamamlananlar)
    kar = gelir - maliyet
    yuzde = kar / gelir * 100 if gelir else 0

    print("\nGELIR VE KAR RAPORU")
    print("Tamamlanan hizmet:", len(tamamlananlar))
    print("Toplam gelir:", gelir, "TL")
    print("Toplam maliyet:", maliyet, "TL")
    print("Toplam kar:", kar, "TL")
    print("Kar yuzdesi: %", round(yuzde, 2))


def numpy_ortalama():
    fiyatlar = [r.fiyat for r in randevular if r.durum == "Tamamlandi"]

    if fiyatlar:
        print("Tamamlanan hizmetlerin ortalama ucreti:",
              round(float(np.mean(fiyatlar)), 2), "TL")
    else:
        print("Ortalama hesaplamak icin tamamlanmis randevu yok.")


def pandas_rapor():
    tamamlananlar = [r for r in randevular if r.durum == "Tamamlandi"]

    if not tamamlananlar:
        print("Rapor icin tamamlanmis randevu yok.")
        return

    veriler = [{
        "Hizmet": r.hizmet,
        "Gelir": r.fiyat,
        "Kar": r.fiyat - r.maliyet
    } for r in tamamlananlar]

    tablo = pd.DataFrame(veriler)
    rapor = tablo.groupby("Hizmet").agg(
        Tamamlanan_Randevu=("Hizmet", "count"),
        Toplam_Gelir=("Gelir", "sum"),
        Toplam_Kar=("Kar", "sum")
    )

    print("\nPANDAS HIZMET RAPORU")
    print(rapor.to_string())


json_yukle()

while True:
    menu_goster()
    secim = input("Seciminiz: ").strip()

    if secim == "1":
        randevu_ekle()
    elif secim == "2":
        randevulari_listele()
    elif secim == "3":
        randevu_ara()
    elif secim == "4":
        randevu_iptal_et()
    elif secim == "5":
        randevu_tamamla()
    elif secim == "6":
        gelir_kar_hesapla()
    elif secim == "7":
        numpy_ortalama()
    elif secim == "8":
        pandas_rapor()
    elif secim == "0":
        json_kaydet()
        print("Kayitlar kaydedildi. Program kapatiliyor.")
        break
    else:
        print("Hatali secim yaptiniz!")
