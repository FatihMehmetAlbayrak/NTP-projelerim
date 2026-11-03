using System;

namespace Hafta5_Evim
{
    class Kisi
    {
        // Tüm nesneler için ortak statik sayaç
        public static int KisiSayisi = 0;

        // Görev 3: Ev adresini tutan const / static readonly alan
        public const string EvAdresi = "Atatürk Mah. Cumhuriyet Cad. No: 42, Çankaya / Ankara";

        private int dogumYili;
        private string meslek = "Belirtilmedi";

        public string Ad { get; set; }

        // Görev 1: Meslek doğrulamalı property (boş girilirse "Belirtilmedi" atanır)
        public string Meslek
        {
            get { return meslek; }
            set
            {
                if (string.IsNullOrWhiteSpace(value))
                    meslek = "Belirtilmedi";
                else
                    meslek = value;
            }
        }

        // Doğum yılı doğrulamalı property
        public int DogumYili
        {
            get { return dogumYili; }
            set
            {
                if (value > 1900 && value <= DateTime.Now.Year)
                    dogumYili = value;
                else
                    Console.WriteLine("Geçersiz doğum yılı!");
            }
        }

        // Yapıcı Metot (Constructor) - Ad, Doğum Yılı ve Meslek alan
        public Kisi(string ad, int dogumYili, string meslek)
        {
            Ad = ad;
            DogumYili = dogumYili; // property set bloğundan geçer (doğrulama)
            Meslek = meslek;       // property set bloğundan geçer (doğrulama)
            KisiSayisi++;          // her yeni kişi oluştukça artar
        }

        // Bölüm 8 (Ödev): Yapıcı Metot Aşırı Yüklemesi (Constructor Overloading) - Sadece ad alan
        public Kisi(string ad)
        {
            Ad = ad;
            DogumYili = 2000;
            Meslek = ""; // Boş gönderildiğinde property otomatik "Belirtilmedi" atar
            KisiSayisi++;
        }

        public int YasHesapla()
        {
            return DateTime.Now.Year - dogumYili;
        }

        public void BilgiYaz()
        {
            Console.WriteLine($"{Ad} - {Meslek} - {YasHesapla()} yaşında");
        }
    }
}
