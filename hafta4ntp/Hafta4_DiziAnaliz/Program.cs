
using System;

namespace Hafta4_DiziAnaliz
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("==================================================");
            Console.WriteLine("   HAFTA 4 - DİZİLER VE METOTLAR UYGULAMASI       ");
            Console.WriteLine("==================================================\n");

            // Adım A: 10 elemanlı int dizisi oluşturup Random ile 1-100 arası sayılarla doldurma
            Random rnd = new Random();
            int[] sayilar = new int[10];
            for (int i = 0; i < sayilar.Length; i++)
            {
                sayilar[i] = rnd.Next(1, 101); // 1 ile 100 arasında (101 hariç)
            }

            // Adım B: Diziyi ekrana yazan metodu çağırma
            Console.WriteLine("Oluşturulan Rastgele Dizi:");
            DiziYaz(sayilar);
            Console.WriteLine();

            // Adım C: Ortalama, en büyük ve en küçük değerlerini hesaplayıp yazdırma
            double ortalamaDegeri = Ortalama(sayilar);
            int enBuyukDeger = EnBuyuk(sayilar);
            int enKucukDeger = EnKucuk(sayilar);

            Console.WriteLine($"Ortalama : {ortalamaDegeri:F2}");
            Console.WriteLine($"En büyük : {enBuyukDeger}");
            Console.WriteLine($"En küçük : {enKucukDeger}");
            Console.WriteLine();

            // Adım D: Array.Sort ile diziyi küçükten büyüğe sıralama
            Array.Sort(sayilar);
            Console.WriteLine("Küçükten Büyüğe Sıralı Dizi (Array.Sort):");
            DiziYaz(sayilar);
            Console.WriteLine();

            // ==================================================
            // 5. KENDİ GÖREVİNİZ (LAB TESLİMİ GÖREVLERİ)
            // ==================================================
            Console.WriteLine("--------------------------------------------------");
            Console.WriteLine("LAB TESLİM GÖREVLERİ SONUÇLARI");
            Console.WriteLine("--------------------------------------------------");

            // Görev 1: Ortalama üstü eleman sayısı
            int ortUstuAdet = OrtalamaUstu(sayilar);
            Console.WriteLine($"Ortalamanın ({ortalamaDegeri:F2}) üzerindeki eleman sayısı: {ortUstuAdet}");
            Console.WriteLine();

            // Görev 2: params kullanan Topla metodunun farklı argümanlarla çağrılması
            Console.WriteLine("params ile Topla Metodu Testleri:");
            int toplam1 = Topla(5, 10);
            int toplam2 = Topla(1, 2, 3, 4);
            int toplam3 = Topla(10, 20, 30, 40, 50);

            Console.WriteLine($"Topla(5, 10)                 => Sonuç: {toplam1}");
            Console.WriteLine($"Topla(1, 2, 3, 4)            => Sonuç: {toplam2}");
            Console.WriteLine($"Topla(10, 20, 30, 40, 50)    => Sonuç: {toplam3}");
            Console.WriteLine();

            // Görev 3: Dizinin ters çevrilmiş halini gösterme
            Array.Reverse(sayilar);
            Console.WriteLine("Ters Çevrilmiş Dizi (Array.Reverse - Büyükten Küçüğe):");
            DiziYaz(sayilar);
            Console.WriteLine();

            // ==================================================
            // 8. ÖDEV (GELECEK HAFTAYA HAZIRLIK) DEMOSU
            // ==================================================
            Console.WriteLine("--------------------------------------------------");
            Console.WriteLine("GELECEK HAFTAYA HAZIRLIK: Ogrenci Sınıfı Demosu");
            Console.WriteLine("--------------------------------------------------");
            Ogrenci ogrenci1 = new Ogrenci("Fatih Albayrak", new int[] { 85, 90, 78, 95 });
            ogrenci1.BilgiYazdir();

            Console.WriteLine("\nProgram başarıyla tamamlandı. Çıkmak için bir tuşa basın...");
        }

        // Adım B: Diziyi ekrana yazdıran metot
        static void DiziYaz(int[] dizi)
        {
            foreach (int x in dizi)
            {
                Console.Write(x + " ");
            }
            Console.WriteLine();
        }

        // Adım C: Dizi ortalamasını hesaplayan metot
        static double Ortalama(int[] dizi)
        {
            int toplam = 0;
            foreach (int x in dizi)
            {
                toplam += x;
            }
            return (double)toplam / dizi.Length;
        }

        // Adım C: Dizideki en büyük elemanı bulan metot
        static int EnBuyuk(int[] dizi)
        {
            int enB = dizi[0];
            for (int i = 1; i < dizi.Length; i++)
            {
                if (dizi[i] > enB)
                {
                    enB = dizi[i];
                }
            }
            return enB;
        }

        // Adım C: Dizideki en küçük elemanı bulan metot
        static int EnKucuk(int[] dizi)
        {
            int enK = dizi[0];
            for (int i = 1; i < dizi.Length; i++)
            {
                if (dizi[i] < enK)
                {
                    enK = dizi[i];
                }
            }
            return enK;
        }

        // 5. Görev 1: Ortalamanın üzerinde kaç eleman olduğunu bulan metot
        static int OrtalamaUstu(int[] dizi)
        {
            double ort = Ortalama(dizi);
            int sayac = 0;
            foreach (int x in dizi)
            {
                if (x > ort)
                {
                    sayac++;
                }
            }
            return sayac;
        }

        // 5. Görev 2: params anahtar sözcüğü ile değişken sayıda parametre alan metot
        static int Topla(params int[] sayilar)
        {
            int toplam = 0;
            foreach (int s in sayilar)
            {
                toplam += s;
            }
            return toplam;
        }
    }

    // 8. Ödev (Gelecek Haftaya Hazırlık): Notlar dizisini ve ortalama hesaplama metodunu barındıran sınıf
    class Ogrenci
    {
        public string AdSoyad { get; set; }
        public int[] Notlar { get; set; }

        public Ogrenci(string adSoyad, int[] notlar)
        {
            AdSoyad = adSoyad;
            Notlar = notlar;
        }

        public double NotOrtalamasi()
        {
            if (Notlar == null || Notlar.Length == 0) return 0.0;
            int toplam = 0;
            foreach (int not in Notlar)
            {
                toplam += not;
            }
            return (double)toplam / Notlar.Length;
        }

        public void BilgiYazdir()
        {
            Console.WriteLine($"Öğrenci: {AdSoyad}");
            Console.Write("Notlar: ");
            foreach (int not in Notlar)
            {
                Console.Write(not + " ");
            }
            Console.WriteLine($"\nNot Ortalaması: {NotOrtalamasi():F2}");
        }
    }
}
