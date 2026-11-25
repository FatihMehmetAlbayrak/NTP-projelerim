using System;
using System.Text;
using System.Text.RegularExpressions;

namespace Hafta8_MetinIsleme
{
    class Program
    {
        static void Main(string[] args)
        {
            // Türkçe karakterlerin konsolda düzgün görüntülenmesi için UTF-8 ayarı
            Console.OutputEncoding = Encoding.UTF8;
            Console.InputEncoding = Encoding.UTF8;

            Console.WriteLine("================================================================================");
            Console.WriteLine("   NESNE TABANLI PROGRAMLAMA - HAFTA 8 LAB UYGULAMASI");
            Console.WriteLine("   Öğrenci No: 250542001 | Ad Soyad: Fatih Mehmet Albayrak");
            Console.WriteLine("================================================================================\n");

            // =========================================================================
            // 4. Uygulama — Bölüm A: Metin İşleme (String Metotları)
            // =========================================================================
            Console.WriteLine("--- [BÖLÜM A: METİN İŞLEME (STRING METOTLARI)] ---");
            string cumle = "   Fırat Üniversitesi Yazılım Mühendisliği   ";
            Console.WriteLine($"Orijinal : [{cumle}]");

            string temiz = cumle.Trim();
            Console.WriteLine($"Trim : [{temiz}]");
            Console.WriteLine($"Büyük : {temiz.ToUpper()}");
            Console.WriteLine($"Küçük : {temiz.ToLower()}");
            Console.WriteLine($"Uzunluk : {temiz.Length}");

            string[] kelimeler = temiz.Split(' ');
            Console.WriteLine($"Kelime sayısı : {kelimeler.Length}");
            Console.WriteLine($"'Yazılım' indeksi : {temiz.IndexOf("Yazılım")}");
            Console.WriteLine($"Replace : {temiz.Replace("Yazılım", "Bilgisayar")}");
            Console.WriteLine($"İlk 5 : {temiz.Substring(0, 5)}");
            Console.WriteLine($"Join : {string.Join("-", kelimeler)}");
            Console.WriteLine();

            // =========================================================================
            // 5. Uygulama — Bölüm B: Biçimlendirme (Format)
            // =========================================================================
            Console.WriteLine("--- [BÖLÜM B: BİÇİMLENDİRME (FORMAT)] ---");
            double fiyat = 1234.5;
            Console.WriteLine($"Binlik : {fiyat:N2}");
            Console.WriteLine($"Yüzde : {0.25:P0}");
            Console.WriteLine($"Para : {fiyat:C}");
            Console.WriteLine(string.Format("[{0,10}]", "sağ"));
            Console.WriteLine(string.Format("[{0,-10}]", "sol"));
            Console.WriteLine();

            // =========================================================================
            // 6. Kendi Göreviniz (Lab Teslimi) - Görev 1: Cümle İşleme ve Ters Birleştirme
            // =========================================================================
            Console.WriteLine("--- [BÖLÜM C: KENDİ GÖREVİNİZ - GÖREV 1: KULLANICI GİRDİSİ VE TERS BİRLEŞTİRME] ---");
            Console.Write("Lütfen bir cümle giriniz: ");
            string? kullaniciMetni = Console.ReadLine();

            if (string.IsNullOrWhiteSpace(kullaniciMetni))
            {
                kullaniciMetni = "Nesne Tabanlı Programlama Dersi Çok Faydalı ve Keyifli";
                Console.WriteLine($"(Varsayılan metin kullanıldı: {kullaniciMetni})");
            }

            // Kelimelere ayırma (Split)
            string[] girilenKelimeler = kullaniciMetni.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);
            Console.WriteLine($"Kelime Sayısı : {girilenKelimeler.Length}");
            Console.WriteLine($"Büyük Harf    : {kullaniciMetni.ToUpper()}");

            // Kelimeleri ters çevirip birleştirme (Split + Array.Reverse + Join)
            string[] tersKelimeler = (string[])girilenKelimeler.Clone();
            Array.Reverse(tersKelimeler);
            string tersBirlestirilmis = string.Join(" ", tersKelimeler);
            Console.WriteLine($"Ters Sıralı   : {tersBirlestirilmis}");
            Console.WriteLine();

            // =========================================================================
            // 6. Kendi Göreviniz (Lab Teslimi) - Görev 2 & 3: Regex ile E-Posta Doğrulama
            // =========================================================================
            Console.WriteLine("--- [BÖLÜM C: KENDİ GÖREVİNİZ - GÖREV 2 & 3: REGEX İLE E-POSTA DOĞRULAMA] ---");
            Console.WriteLine("Kural Kalıbı: ^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$");
            Console.WriteLine();

            // En az üç örnek metin ile test (biri geçerli, biri geçersiz)
            string[] ornekEpostalar = new string[]
            {
                "fatih.albayrak@firat.edu.tr",
                "250542001@ogr.firat.edu.tr",
                "gecersiz-eposta@com",
                "hatali.adres@@domain..com",
                "iletisim@albayrak.dev"
            };

            Console.WriteLine("Otomatik Test Örnekleri:");
            foreach (var email in ornekEpostalar)
            {
                bool gecerliMi = EPostaDogrula(email);
                string durum = gecerliMi ? "Geçerli" : "Geçersiz";
                Console.WriteLine($"  [{durum,-8}] -> {email}");
            }
            Console.WriteLine();

            // Kullanıcıdan dinamik e-posta testi alma
            Console.Write("Test etmek istediğiniz bir e-posta adresi giriniz (Boş geçilebilir): ");
            string? kullaniciEposta = Console.ReadLine();
            if (!string.IsNullOrWhiteSpace(kullaniciEposta))
            {
                bool sonuc = EPostaDogrula(kullaniciEposta);
                Console.WriteLine($"Girilen Adres: {kullaniciEposta} -> {(sonuc ? "Geçerli" : "Geçersiz")}");
            }
            Console.WriteLine();

            // =========================================================================
            // 9. Ödev: Gelecek Haftaya Hazırlık (Metin İstatistiği)
            // =========================================================================
            Console.WriteLine("--- [BÖLÜM D: GELECEK HAFTAYA HAZIRLIK ÖDEVİ (METİN İSTATİSTİĞİ)] ---");
            string ornekParagraf = "Yazılım mühendisliği disiplini karmaşık problemleri sistematik yaklaşımlarla çözmeyi hedefler.";
            Console.WriteLine($"Örnek Paragraf: \"{ornekParagraf}\"");

            MetinIstatistigiHesapla(ornekParagraf);

            Console.WriteLine("\n================================================================================");
            Console.WriteLine("   UYGULAMA BAŞARIYLA TAMAMLANDI");
            Console.WriteLine("================================================================================");
        }

        /// <summary>
        /// System.Text.RegularExpressions.Regex sınıfını kullanarak e-posta adresini doğrular.
        /// Kalıp: ^[\w\.-]+@[\w\.-]+\.\w+$
        /// </summary>
        public static bool EPostaDogrula(string eposta)
        {
            if (string.IsNullOrWhiteSpace(eposta))
                return false;

            string desen = @"^[\w\.-]+@[\w\.-]+\.\w+$";
            return Regex.IsMatch(eposta.Trim(), desen);
        }

        /// <summary>
        /// Girilen paragrafta kelime sayısını, boşluksuz karakter sayısını ve en uzun kelimeyi bulur.
        /// </summary>
        public static void MetinIstatistigiHesapla(string paragraf)
        {
            if (string.IsNullOrWhiteSpace(paragraf))
            {
                Console.WriteLine("Paragraf boş!");
                return;
            }

            // Split ile kelimelere ayırma
            string[] kelimeler = paragraf.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);
            int kelimeSayisi = kelimeler.Length;

            // Boşluksuz karakter sayısı
            string bosluksuz = paragraf.Replace(" ", "");
            int karakterSayisi = bosluksuz.Length;

            // Foreach ile en uzun kelimeyi bulma
            string enUzunKelime = "";
            foreach (var k in kelimeler)
            {
                // Noktalama işaretlerini temizleyerek net kelime uzunluğuna bakalım
                string temizKelime = Regex.Replace(k, @"[^\w]", "");
                if (temizKelime.Length > enUzunKelime.Length)
                {
                    enUzunKelime = temizKelime;
                }
            }

            Console.WriteLine($"  Toplam Kelime Sayısı        : {kelimeSayisi}");
            Console.WriteLine($"  Boşluksuz Karakter Sayısı   : {karakterSayisi}");
            Console.WriteLine($"  En Uzun Kelime              : \"{enUzunKelime}\" ({enUzunKelime.Length} karakter)");
        }
    }
}
