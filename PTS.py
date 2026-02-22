import os
import random
from datetime import datetime, date
import time

class DosyaYoneticisi:
    @staticmethod
    def yaz(dosya_adi, veri):
        with open(dosya_adi, "a", encoding="utf-8") as f:
            f.write(veri + "\n")

    @staticmethod
    def sil(dosya_adi, silinecek_id):
        if not os.path.exists(dosya_adi): return False
        
        silindi = False
        with open(dosya_adi, "r", encoding="utf-8") as f:
            satirlar = f.readlines()
            
        with open(dosya_adi, "w", encoding="utf-8") as f:
            for satir in satirlar:
                if not satir.startswith(str(silinecek_id) + " |"):
                    f.write(satir)
                else:
                    silindi = True
        return silindi

    @staticmethod
    def id_kontrol(dosya_adi, aranan_id):
        if not os.path.exists(dosya_adi): return False
        with open(dosya_adi, "r", encoding="utf-8") as f:
            for satir in f:
                if satir.startswith(str(aranan_id) + " |"):
                    return True
        return False

# POZİSYON
class Pozisyon:
    def __init__(self, ad, seviye):
        self.pozisyon_id = random.randint(100, 999)
        self.ad = ad
        self.seviye = seviye
    
    def kaydet(self):
        # Dosyayı her seferinde şişirmemek için sadece bellekte tutuyoruz bu örnekte
        # Gerçek uygulamada burası da kontrol edilerek yazılır.
        DosyaYoneticisi.yaz("pozisyonlar.txt", f"{self.pozisyon_id} | {self.ad} | {self.seviye}")
        return self.pozisyon_id

# DEPARTMAN
class Departman:
    def __init__(self, ad):
        self.departman_id = random.randint(10, 99)
        self.ad = ad
        self.sorumlu_personel = None

    def kaydet(self):
        DosyaYoneticisi.yaz("departmanlar.txt", f"{self.departman_id} | {self.ad}")
        return self.departman_id

# MAAŞ BORDROSU
class MaasBordrosu:
    def __init__(self, personel_id, temel_maas, primler=0, kesintiler=0):
        self.bordro_id = random.randint(5000, 9999)
        self.personel_id = personel_id
        self.temel_maas = temel_maas
        self.primler = primler
        self.kesintiler = kesintiler
    
    def bordro_hesapla(self):
        return (self.temel_maas + self.primler) - self.kesintiler
   
    def bordro_olustur(self):
        net = self.bordro_hesapla()
        veri = f"{self.bordro_id} | PID:{self.personel_id} | Net:{net} TL"
        DosyaYoneticisi.yaz("maas_bordrolari.txt", veri)
        print(f"    Bordro dosyaya yazıldı. Tutar: {net} TL")

# İZİN KAYDI
class IzinKaydi:
    def __init__(self, personel_id, baslangic, bitis):
        self.izin_id = random.randint(1000, 4999)
        self.personel_id = personel_id
        self.baslangic_tarihi = baslangic
        self.bitis_tarihi = bitis
        self.durum = "Bekliyor"

    def durum_guncelle(self):
        self.durum = "Onaylandı"
        self.kaydet()

    def kaydet(self):
        veri = f"{self.izin_id} | PID:{self.personel_id} | {self.durum}"
        DosyaYoneticisi.yaz("izinler.txt", veri)

# PERSONEL
class Personel:
    def __init__(self, ad, soyad, pozisyon_id, departman_id, maas):
        self.personelID = random.randint(10000, 99999)
        self.ad = ad
        self.soyad = soyad
        self.email = f"{ad.lower()}.{soyad.lower()}44@tunahanersan.com"
        self.telefon = "555-0101"
        self.departman = departman_id
        self.pozisyon = pozisyon_id 
        self.maasBodrosu = maas 
        self.GirisTarihi = str(date.today())
   
    def bilgiTalebiOlustur(self, konu):
        with open("talepler.txt", "a", encoding="utf-8") as dosya:
            dosya.write(f"Ad: {self.ad} {self.soyad} | Konu: {konu}\n")
    
    def kaydet(self):
        veri = f"{self.personelID} | {self.ad} {self.soyad} | {self.email} | DeptID:{self.departman} | PosID:{self.pozisyon}"
        DosyaYoneticisi.yaz("personeller.txt", veri)

# YÖNETİCİ
class Yonetici(Personel):
    def __init__(self, ad, soyad, pozisyon_id, departman_id, maas):
        super().__init__(ad, soyad, pozisyon_id, departman_id, maas)
        self.yonetici_id = random.randint(1, 99)
    
    def personelAtama(self, personel):
        print(f"    Yönetici {self.soyad}, {personel.ad} kişisini sisteme ekledi.")
        personel.kaydet()

    def personel_cikar(self, pid):
        sonuc = DosyaYoneticisi.sil("personeller.txt", pid)
        return sonuc

if __name__ == "__main__":

    mevcut_departmanlar = [
        Departman("Yazılım"),
        Departman("İnsan Kaynakları (İK)"),
        Departman("Yönetim"),
        Departman("Pazarlama"),
        Departman("Muhasebe")
    ]
    
    mevcut_pozisyonlar = [
        Pozisyon("Genel Müdür", "Yönetici"),
        Pozisyon("Takım Lideri", "Senior"),
        Pozisyon("Kıdemli Uzman", "Senior"),
        Pozisyon("Uzman Yardımcısı", "Junior"),
        Pozisyon("Stajyer", "Junior")
    ]

    
    admin_pos = mevcut_pozisyonlar[0] 
    admin_dept = mevcut_departmanlar[2]
    aktif_yonetici = Yonetici("Sistem", "Admin", admin_pos.pozisyon_id, admin_dept.departman_id, 90000)

    while True:
        print("\n" + "="*45)
        print("   PERSONEL YÖNETİM SİSTEMİ (GELİŞMİŞ MENÜ)   ")
        print("="*45)
        print("1. Yeni Personel İşe Al (Detaylı Seçim)")
        print("2. Mevcut Personelleri Listele")
        print("3. Personel İşten Çıkar (Sil)")
        print("4. Maaş Bordrosu Oluştur")
        print("5. İzin Talebi Oluştur")
        print("6. Dilek/İstek Bildir")
        print("7. Çıkış")
        print("-" * 45)
        
        secim = input("İşlem Seçiniz (1-7): ")

        if secim == "1":
            print("\n--- YENİ PERSONEL BİLGİLERİ ---")
            ad = input("Ad: ")
            soyad = input("Soyad: ")
            
            
            print("\n--- DEPARTMAN SEÇİNİZ ---")
            for i, d in enumerate(mevcut_departmanlar, 1):
                print(f"{i}. {d.ad} (ID: {d.departman_id})")
            
            while True:
                try:
                    d_secim = int(input("Departman No Giriniz: "))
                    if 1 <= d_secim <= len(mevcut_departmanlar):
                        secilen_dept = mevcut_departmanlar[d_secim-1]
                        print(f"Seçilen: {secilen_dept.ad}")
                        break
                    else:
                        print("Lütfen listedeki numaralardan birini girin!")
                except ValueError:
                    print("Lütfen sayı giriniz.")

            
            print("\n--- POZİSYON SEÇİNİZ ---")
            for i, p in enumerate(mevcut_pozisyonlar, 1):
                print(f"{i}. {p.ad} - {p.seviye} (ID: {p.pozisyon_id})")
            
            while True:
                try:
                    p_secim = int(input("Pozisyon No Giriniz: "))
                    if 1 <= p_secim <= len(mevcut_pozisyonlar):
                        secilen_pos = mevcut_pozisyonlar[p_secim-1]
                        print(f"Seçilen: {secilen_pos.ad}")
                        break
                    else:
                        print("Lütfen listedeki numaralardan birini girin!")
                except ValueError:
                    print("Lütfen sayı giriniz.")

            try:
                maas = float(input("\nMaaş Tutarı: "))
            except ValueError:
                maas = 17002
            
            
            yeni_personel = Personel(ad, soyad, secilen_pos.pozisyon_id, secilen_dept.departman_id, maas)
            aktif_yonetici.personelAtama(yeni_personel)
            
            time.sleep(0.5)
            print("\n>>> İŞLEM BAŞARIYLA TAMAMLANDI <<<")

        elif secim == "2":
            print("\n--- PERSONEL LİSTESİ ---")
            if os.path.exists("personeller.txt"):
                with open("personeller.txt", "r", encoding="utf-8") as f:
                    print(f.read())
                print(">>> İŞLEM BAŞARIYLA TAMAMLANDI <<<")
            else:
                print("Henüz kayıt bulunmamaktadır.")

        elif secim == "3":
            print("\n--- PERSONEL SİLME ---")
            silinecek_id = input("Silinecek ID: ")
            if aktif_yonetici.personel_cikar(silinecek_id):
                print("\n>>> İŞLEM BAŞARIYLA TAMAMLANDI (Personel Silindi) <<<")
            else:
                print(f"\n>>> HATA: {silinecek_id} NUMARALI ID BULUNAMADI! <<<")

        elif secim == "4":
            print("\n--- MAAŞ BORDROSU ---")
            pid = input("Personel ID: ")
            if DosyaYoneticisi.id_kontrol("personeller.txt", pid):
                tutar = float(input("Maaş: "))
                MaasBordrosu(pid, tutar).bordro_olustur()
                print("\n>>> İŞLEM BAŞARIYLA TAMAMLANDI <<<")
            else:
                print(f"\n>>> HATA: {pid} ID'Lİ PERSONEL YOK! <<<")

        elif secim == "5":
            print("\n--- İZİN TALEBİ ---")
            pid = input("Personel ID: ")
            if DosyaYoneticisi.id_kontrol("personeller.txt", pid):
                bas = input("Başlangıç (GG.AA.YYYY): ")
                bit = input("Bitiş (GG.AA.YYYY): ")
                IzinKaydi(pid, bas, bit).durum_guncelle()
                print("\n>>> İŞLEM BAŞARIYLA TAMAMLANDI <<<")
            else:
                print(f"\n>>> HATA: {pid} ID'Lİ PERSONEL YOK! <<<")

        elif secim == "6":
            print("\n--- DİLEK / İSTEK ---")
            isim = input("Ad Soyad: ")
            mesaj = input("Mesajınız: ")
            Personel(isim.split()[0], isim.split()[-1], 0, 0, 0).bilgiTalebiOlustur(mesaj)
            print("\n>>> İŞLEM BAŞARIYLA TAMAMLANDI <<<")

        elif secim == "7":
            print("Çıkış yapılıyor...")
            break
        
        else:
            print("Geçersiz seçim.")