using System;

namespace Hafta5_Evim
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.OutputEncoding = System.Text.Encoding.UTF8;

            Ev evim = new Ev();

            // Görev 4: En az 4 kişi ekleme (ve Görev 1 boş meslek doğrulama testi + Ödev aşırı yükleme testi)
            evim.UyeEkle(new Kisi("Anne", 1970, "Öğretmen"));
            evim.UyeEkle(new Kisi("Baba", 1968, "Mühendis"));
            evim.UyeEkle(new Kisi("Fatih Mehmet Albayrak", 2004, "Öğrenci"));
            evim.UyeEkle(new Kisi("Kardeş", 2012, ""));       // Boş meslek -> "Belirtilmedi" atanır
            evim.UyeEkle(new Kisi("Dede", 1945, "Emekli"));   // 5. kişi (En yaşlı üye)

            Console.WriteLine("==================================================");
            Console.WriteLine("           HAFTA 5 - EVİM UYGULAMASI              ");
            Console.WriteLine("==================================================");
            Console.WriteLine("Ad Soyad     : Fatih Mehmet Albayrak");
            Console.WriteLine("Öğrenci No   : 250542001");

            // Görev 3: Kisi sınıfındaki const EvAdresi alanını yazdırma
            Console.WriteLine($"Ev Adresi    : {Kisi.EvAdresi}");
            Console.WriteLine("--------------------------------------------------");

            Console.WriteLine("--- EV ÜYELERİ ---");
            evim.TumUyeleriYaz();
            Console.WriteLine("--------------------------------------------------");

            // Görev 2 & 4: Ortalama yaş, en yaşlı kişi ve toplam kişi sayısını yazdırma
            Kisi enYasli = evim.EnYasli();
            Console.WriteLine($"Ortalama yaş : {evim.OrtalamaYas():F1}");
            if (enYasli != null)
            {
                Console.WriteLine($"En yaşlı üye : {enYasli.Ad} ({enYasli.Meslek}, {enYasli.YasHesapla()} yaşında)");
            }
            Console.WriteLine($"Toplam kişi  : {Kisi.KisiSayisi}");
            Console.WriteLine("==================================================");
        }
    }
}
