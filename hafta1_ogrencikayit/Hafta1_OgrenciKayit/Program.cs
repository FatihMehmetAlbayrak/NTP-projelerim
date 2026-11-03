using System;

namespace Hafta1_OgrenciKayit
{
    class Program
    {
        static void Main(string[] args)
        {
            // Program Başlığı (Lab Görevi Madde 3)
            Console.WriteLine("========================================");
            Console.WriteLine("       --- ÖĞRENCİ KAYIT SİSTEMİ ---    ");
            Console.WriteLine("========================================\n");

            // 1. ÖĞRENCİ BİLGİLERİ (ogr1 nesnesi)
            Console.WriteLine(">> 1. Öğrenci Bilgilerini Giriniz:");
            Ogrenci ogr1 = new Ogrenci();

            Console.Write("Ad: ");
            ogr1.Ad = Console.ReadLine();

            Console.Write("Soyad: ");
            ogr1.Soyad = Console.ReadLine();

            Console.Write("Numara: ");
            ogr1.Numara = int.Parse(Console.ReadLine());

            Console.Write("Vize Notu (0-100): ");
            ogr1.Vize = double.Parse(Console.ReadLine());

            Console.Write("Final Notu (0-100): ");
            ogr1.Final = double.Parse(Console.ReadLine());

            Console.WriteLine();

            // 2. ÖĞRENCİ BİLGİLERİ (ogr2 nesnesi - Lab Görevi Madde 1)
            Console.WriteLine(">> 2. Öğrenci Bilgilerini Giriniz:");
            Ogrenci ogr2 = new Ogrenci();

            Console.Write("Ad: ");
            ogr2.Ad = Console.ReadLine();

            Console.Write("Soyad: ");
            ogr2.Soyad = Console.ReadLine();

            Console.Write("Numara: ");
            ogr2.Numara = int.Parse(Console.ReadLine());

            Console.Write("Vize Notu (0-100): ");
            ogr2.Vize = double.Parse(Console.ReadLine());

            Console.Write("Final Notu (0-100): ");
            ogr2.Final = double.Parse(Console.ReadLine());

            Console.WriteLine();

            // 3. ÖĞRENCİ BİLGİLERİ (ogr3 nesnesi - Gelecek Haftaya Hazırlık Ödevi)
            Console.WriteLine(">> 3. Öğrenci Bilgilerini Giriniz:");
            Ogrenci ogr3 = new Ogrenci();

            Console.Write("Ad: ");
            ogr3.Ad = Console.ReadLine();

            Console.Write("Soyad: ");
            ogr3.Soyad = Console.ReadLine();

            Console.Write("Numara: ");
            ogr3.Numara = int.Parse(Console.ReadLine());

            Console.Write("Vize Notu (0-100): ");
            ogr3.Vize = double.Parse(Console.ReadLine());

            Console.Write("Final Notu (0-100): ");
            ogr3.Final = double.Parse(Console.ReadLine());

            Console.WriteLine("\n========================================");
            Console.WriteLine("           ÖĞRENCİ LİSTESİ VE NOTLAR    ");
            Console.WriteLine("========================================");

            // 1. Öğrenci Yazdırma
            ogr1.BilgiYazdir();
            Console.WriteLine($"Ortalama: {ogr1.OrtalamaHesapla():F2}\n");

            // 2. Öğrenci Yazdırma
            ogr2.BilgiYazdir();
            Console.WriteLine($"Ortalama: {ogr2.OrtalamaHesapla():F2}\n");

            // 3. Öğrenci Yazdırma
            ogr3.BilgiYazdir();
            Console.WriteLine($"Ortalama: {ogr3.OrtalamaHesapla():F2}\n");

            // Gelecek Haftaya Hazırlık (Bölüm 11): En yüksek ortalamaya sahip öğrenciyi bulma
            Console.WriteLine("========================================");
            Console.WriteLine("         EN BAŞARILI ÖĞRENCİ           ");
            Console.WriteLine("========================================");

            Ogrenci enBasarili = ogr1;

            if (ogr2.OrtalamaHesapla() > enBasarili.OrtalamaHesapla())
            {
                enBasarili = ogr2;
            }

            if (ogr3.OrtalamaHesapla() > enBasarili.OrtalamaHesapla())
            {
                enBasarili = ogr3;
            }

            Console.WriteLine($"En yüksek ortalamaya sahip öğrenci: {enBasarili.Ad} {enBasarili.Soyad} (No: {enBasarili.Numara})");
            Console.WriteLine($"Ortalama: {enBasarili.OrtalamaHesapla():F2}");
            Console.WriteLine("========================================");

            Console.WriteLine("\nProgram başarıyla tamamlandı.");
            if (!Console.IsInputRedirected)
            {
                Console.WriteLine("Çıkmak için bir tuşa basınız...");
                Console.ReadKey();
            }
        }
    }
}
