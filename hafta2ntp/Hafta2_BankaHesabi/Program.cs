using System;

namespace Hafta2_BankaHesabi
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("==================================================");
            Console.WriteLine("   HAFTA 2: KAPSÜLLEME (ENCAPSULATION) UYGULAMASI  ");
            Console.WriteLine("==================================================\n");

            // ------------------------------------------------------------------------
            // ADIM 1: İlk Hesabın Oluşturulması ve Temel İşlemler (Föy Bölüm 5)
            // ------------------------------------------------------------------------
            Console.WriteLine("--- 1. HESAP TESTİ (Ayşe Yılmaz) ---");
            Hesap hesap1 = new Hesap("Ayşe Yılmaz", "TR1001", 500, 15.0);

            Console.WriteLine($"Hesap Sahibi       : {hesap1.SahipAdi}");
            Console.WriteLine($"Hesap Numarası     : {hesap1.HesapNo}");
            Console.WriteLine($"Faiz Oranı         : %{hesap1.FaizOrani}");
            Console.WriteLine($"Başlangıç Bakiyesi : {hesap1.Bakiye} TL\n");

            // Para yatırma ve çekme işlemleri
            hesap1.ParaYatir(250);   // Beklenen: 750 TL
            hesap1.ParaCek(1000);    // Beklenen: Yetersiz bakiye!
            hesap1.ParaCek(300);     // Beklenen: 450 TL

            // ------------------------------------------------------------------------
            // KAPSÜLLEME KANITI:
            // Aşağıdaki satırın başındaki yorum '//' kaldırılırsa derleme hatası (CS0122) verir:
            // "Hesap.bakiye is inaccessible due to its protection level"
            // ------------------------------------------------------------------------
            // hesap1.bakiye = 1000000; // <-- HATA: bakiye private olduğu için dışarıdan doğrudan erişilemez!

            Console.WriteLine($"1. Hesap Ara Bakiye: {hesap1.Bakiye} TL\n");

            // ------------------------------------------------------------------------
            // ADIM 2: İkinci Hesabın Oluşturulması ve Görev Kriterleri (Föy Bölüm 6)
            // ------------------------------------------------------------------------
            Console.WriteLine("--- 2. HESAP TESTİ (Mehmet Demir) ---");
            Hesap hesap2 = new Hesap("Mehmet Demir", "TR2002", 1200, 10.5);

            Console.WriteLine($"Hesap Sahibi       : {hesap2.SahipAdi}");
            Console.WriteLine($"Hesap Numarası     : {hesap2.HesapNo}");
            Console.WriteLine($"Faiz Oranı         : %{hesap2.FaizOrani}");
            Console.WriteLine($"Başlangıç Bakiyesi : {hesap2.Bakiye} TL\n");

            // 2. hesap işlemleri
            hesap2.ParaYatir(300);   // Beklenen: 1500 TL
            hesap2.ParaCek(500);     // Beklenen: 1000 TL

            // ------------------------------------------------------------------------
            // ADIM 3: Geçersiz İşlem ve Doğrulama (Validation) Testleri
            // ------------------------------------------------------------------------
            Console.WriteLine("\n--- GEÇERSİZ İŞLEM VE DOĞRULAMA TESTLERİ ---");

            Console.WriteLine("[Test 1: Negatif Tutar Yatırma Denemesi]");
            hesap1.ParaYatir(-150);

            Console.WriteLine("\n[Test 2: Negatif Tutar Çekme Denemesi]");
            hesap2.ParaCek(-50);

            Console.WriteLine("\n[Test 3: Doğrulamalı FaizOrani Property Negatif Atama Denemesi]");
            Console.WriteLine($"Mevcut Faiz Oranı: %{hesap2.FaizOrani}");
            hesap2.FaizOrani = -5.0; // Negatif değer engellenmeli
            Console.WriteLine($"Deneme Sonrası Faiz Oranı: %{hesap2.FaizOrani}");

            Console.WriteLine("\n[Test 4: Negatif Başlangıç Bakiyesi ile Hesap Açma Denemesi]");
            Hesap hataliHesap = new Hesap("Geçersiz Kullanıcı", "TR9999", -250);
            Console.WriteLine($"Negatif (-250 TL) ile başlatılan hesabın bakiyesi: {hataliHesap.Bakiye} TL (Sıfıra eşitlendi)");

            // ------------------------------------------------------------------------
            // ADIM 4: Gelecek Haftaya Hazırlık - Para Transferi (Föy Bölüm 9)
            // ------------------------------------------------------------------------
            Console.WriteLine("\n--- HESAPLAR ARASI PARA TRANSFERİ TESTİ (ÖDEV KISMI) ---");
            
            // Başarılı transfer: Ayşe Yılmaz -> Mehmet Demir 200 TL
            hesap1.ParaTransferi(hesap2, 200);

            // Başarısız transfer: Yetersiz bakiye transfer denemesi
            hesap1.ParaTransferi(hesap2, 5000);

            // ------------------------------------------------------------------------
            // ADIM 5: Son Durum ve Bakiye Özeti
            // ------------------------------------------------------------------------
            Console.WriteLine("\n==================================================");
            Console.WriteLine("                GÜNCEL HESAP ÖZETİ                ");
            Console.WriteLine("==================================================");
            Console.WriteLine($"1. Hesap ({hesap1.HesapNo} - {hesap1.SahipAdi}):");
            Console.WriteLine($"   Son Bakiye : {hesap1.Bakiye} TL");
            Console.WriteLine($"   Faiz Oranı : %{hesap1.FaizOrani}");
            Console.WriteLine("--------------------------------------------------");
            Console.WriteLine($"2. Hesap ({hesap2.HesapNo} - {hesap2.SahipAdi}):");
            Console.WriteLine($"   Son Bakiye : {hesap2.Bakiye} TL");
            Console.WriteLine($"   Faiz Oranı : %{hesap2.FaizOrani}");
            Console.WriteLine("==================================================");
        }
    }
}
