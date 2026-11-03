using System;

namespace Hafta2_BankaHesabi
{
    public class Hesap
    {
        // 1. Private Alanlar (Fields) - Veri gizleme (Encapsulation)
        private double bakiye;    // Dışarıdan doğrudan erişilemez
        private double faizOrani; // Negatif değer kabul etmeyen faiz oranı

        // 2. Özellikler (Properties)
        // Salt-okunur (sadece get var, yalnızca constructor içinde atanabilir)
        public string HesapNo { get; }

        // Auto-property (doğrulama gerektirmeyen durumlar için kısa yazım)
        public string SahipAdi { get; set; }

        // Salt-okunur property (yalnızca get içerir, bakiye dışarıdan doğrudan değiştirilemez)
        public double Bakiye
        {
            get { return bakiye; }
        }

        // Doğrulamalı property (set içinde negatif değer kontrolü yapılır)
        public double FaizOrani
        {
            get { return faizOrani; }
            set
            {
                if (value < 0)
                {
                    Console.WriteLine("Uyarı: Faiz oranı negatif olamaz! Değer atanmadı.");
                    return;
                }
                faizOrani = value;
            }
        }

        // 3. Constructor (Yapıcı Metot)
        // Nesne oluşturulurken başlangıç değerlerini atar ve tutarlılığı sağlar.
        public Hesap(string sahipAdi, string hesapNo, double baslangicBakiye, double faizOrani = 0)
        {
            SahipAdi = sahipAdi;
            HesapNo = hesapNo;
            // Negatif başlangıç bakiyesini engelliyoruz:
            bakiye = baslangicBakiye >= 0 ? baslangicBakiye : 0;
            FaizOrani = faizOrani;
        }

        // 4. Metotlar (Bakiye yalnızca bu kontrollü metotlarla güncellenebilir)
        public void ParaYatir(double tutar)
        {
            if (tutar <= 0)
            {
                Console.WriteLine("Yatırılacak tutar pozitif olmalı!");
                return;
            }
            bakiye += tutar;
            Console.WriteLine($"{tutar} TL yatırıldı. Yeni bakiye: {bakiye} TL");
        }

        public void ParaCek(double tutar)
        {
            if (tutar <= 0)
            {
                Console.WriteLine("Çekilecek tutar pozitif olmalı!");
                return;
            }
            if (tutar > bakiye)
            {
                Console.WriteLine("Yetersiz bakiye!");
                return;
            }
            bakiye -= tutar;
            Console.WriteLine($"{tutar} TL çekildi. Yeni bakiye: {bakiye} TL");
        }

        // 5. Ödev / Gelecek Haftaya Hazırlık Metodu: Nesneler Arası İlişki
        public void ParaTransferi(Hesap hedefHesap, double tutar)
        {
            if (hedefHesap == null)
            {
                Console.WriteLine("Hata: Hedef hesap bulunamadı!");
                return;
            }

            if (tutar <= 0)
            {
                Console.WriteLine("Transfer edilecek tutar pozitif olmalı!");
                return;
            }

            if (tutar > bakiye)
            {
                Console.WriteLine($"Transfer başarısız: Yetersiz bakiye! ({SahipAdi} mevcut: {bakiye} TL, istenen: {tutar} TL)");
                return;
            }

            bakiye -= tutar;
            hedefHesap.bakiye += tutar;
            Console.WriteLine($"{SahipAdi} ({HesapNo}) hesabından {hedefHesap.SahipAdi} ({hedefHesap.HesapNo}) hesabına {tutar} TL transfer edildi.");
            Console.WriteLine($"Yeni Bakiyeler -> {SahipAdi}: {bakiye} TL | {hedefHesap.SahipAdi}: {hedefHesap.bakiye} TL");
        }
    }
}
