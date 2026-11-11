using System;
using BankaHesap = Bankacilik.Hesap; // takma isim 1
using OyunHesap = Oyun.Hesap;        // takma isim 2
using OkulHesap = Okul.Hesap;        // takma isim 3 (Görev 1)
using MatematikKutuphane;            // kütüphaneyi dâhil et

namespace Bankacilik
{
    class Hesap
    {
        public double Bakiye;
        public void Yaz() => Console.WriteLine($"Banka bakiyesi: {Bakiye} TL");
    }
}

namespace Oyun
{
    class Hesap
    {
        public int Puan;
        public void Yaz() => Console.WriteLine($"Oyun puanı: {Puan}");
    }
}

// Görev 1: Üçüncü isim alanı (Okul) ve öğrenci not hesabı yapan Hesap sınıfı
namespace Okul
{
    class Hesap
    {
        public string OgrenciAd = "";
        public double Vize;
        public double Final;

        public double OrtalamaHesapla() => (Vize * 0.4) + (Final * 0.6);

        public void Yaz() => Console.WriteLine(
            $"Öğrenci: {OgrenciAd} | Vize: {Vize}, Final: {Final} | Not Ortalaması: {OrtalamaHesapla():F1}");
    }
}

namespace Hafta7_IsimAlanlari
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.OutputEncoding = System.Text.Encoding.UTF8;

            Console.WriteLine("============================================================");
            Console.WriteLine("   NESNE TABANLI PROGRAMLAMA - HAFTA 7 LABORATUVAR UYGULAMASI");
            Console.WriteLine("   Öğrenci: Fatih Mehmet Albayrak | No: 250542001");
            Console.WriteLine("============================================================\n");

            // 1. Bölüm A & Görev 1: İsim Alanları ve Takma İsim (Alias) Kullanımı
            Console.WriteLine("--- [Bölüm A & Görev 1] İsim Alanları ve Takma İsimler ---");
            BankaHesap banka = new BankaHesap();
            banka.Bakiye = 1500;
            banka.Yaz();

            OyunHesap oyun = new OyunHesap();
            oyun.Puan = 350;
            oyun.Yaz();

            OkulHesap okul = new OkulHesap();
            okul.OgrenciAd = "Fatih Mehmet Albayrak";
            okul.Vize = 85;
            okul.Final = 90;
            okul.Yaz();
            Console.WriteLine();

            // 2. Bölüm B & Görev 2: MatematikKutuphane (.dll) Kullanımı ve Us Metodu
            Console.WriteLine("--- [Bölüm B & Görev 2] MatematikKutuphane (.dll) Kullanımı ---");
            Console.WriteLine($"Topla(7, 5) = {Islemler.Topla(7, 5)}");
            Console.WriteLine($"5! = {Islemler.Faktoriyel(5)}");
            Console.WriteLine($"Us(2, 8) = {Islemler.Us(2, 8)}");
            Console.WriteLine($"Us(3, 4) = {Islemler.Us(3, 4)}");
            Console.WriteLine();

            // 3. Görev 3: İç İçe İsim Alanına Tam Adıyla Erişim
            Console.WriteLine("--- [Görev 3] İç İçe İsim Alanı (MatematikKutuphane.Ileri) ---");
            double hipotenus = MatematikKutuphane.Ileri.IleriHesaplamalar.Hipotenus(3, 4);
            int ebob = MatematikKutuphane.Ileri.IleriHesaplamalar.Ebob(24, 36);
            Console.WriteLine($"MatematikKutuphane.Ileri.IleriHesaplamalar.Hipotenus(3, 4) = {hipotenus}");
            Console.WriteLine($"MatematikKutuphane.Ileri.IleriHesaplamalar.Ebob(24, 36) = {ebob}");
            Console.WriteLine();

            // 4. Bölüm 9 (Ödev): 1-20 Arası Sayıların Asallık Durumu
            Console.WriteLine("--- [Bölüm 9 - Ödev] 1-20 Arası Sayıların Asallık Durumu ---");
            for (int sayi = 1; sayi <= 20; sayi++)
            {
                bool asal = Islemler.AsalMi(sayi);
                string durum = asal ? "Asal" : "Asal Değil";
                Console.Write($"{sayi,2}: {durum,-12}");
                if (sayi % 4 == 0)
                    Console.WriteLine();
            }
            Console.WriteLine("============================================================");
        }
    }
}
