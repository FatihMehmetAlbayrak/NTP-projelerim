using System;
using System.Collections.Generic;

namespace Hafta10_Depo
{
    // Adım A: Kendi istisna sınıfımız (Exception'dan türer)
    class IndeksDisiHatasi : Exception
    {
        public IndeksDisiHatasi(string mesaj) : base(mesaj) { }
    }

    // Adım A: Olay için temsilci (delegate)
    delegate void ElemanEklendiHandler(object eleman);

    // Adım B & Lab Görevi: Şablon (generic) Depo sınıfı + olay + Sil metodu
    class Depo<T>
    {
        private List<T> elemanlar = new List<T>();

        public event ElemanEklendiHandler? ElemanEklendi; // olay

        public int Sayi
        {
            get { return elemanlar.Count; }
        }

        public void Ekle(T eleman)
        {
            elemanlar.Add(eleman);
            if (ElemanEklendi != null) // dinleyen varsa
            {
                ElemanEklendi(eleman!); // olayı tetikle
            }
        }

        public T Getir(int indeks)
        {
            if (indeks < 0 || indeks >= elemanlar.Count)
            {
                throw new IndeksDisiHatasi($"Geçersiz indeks (Getir): {indeks} (Mevcut eleman sayısı: {elemanlar.Count})");
            }
            return elemanlar[indeks];
        }

        // Lab Görevi 1: Depo<T> sınıfına Sil(int indeks) metodu eklenmesi
        public T Sil(int indeks)
        {
            if (indeks < 0 || indeks >= elemanlar.Count)
            {
                throw new IndeksDisiHatasi($"Geçersiz indeks (Sil): {indeks} (Mevcut eleman sayısı: {elemanlar.Count})");
            }

            T silinen = elemanlar[indeks];
            elemanlar.RemoveAt(indeks);
            return silinen;
        }

        // Elemanları düzenli yazdırmak için yardımcı metot
        public void Listele(string baslik)
        {
            Console.WriteLine($"--- {baslik} (Toplam: {elemanlar.Count}) ---");
            if (elemanlar.Count == 0)
            {
                Console.WriteLine("  (Depo boş)");
                return;
            }

            for (int i = 0; i < elemanlar.Count; i++)
            {
                Console.WriteLine($"  [{i}] {elemanlar[i]}");
            }
        }
    }

    class Program
    {
        // Çoklu temsilci (multicast delegate) için toplam ekleme sayacı
        private static int toplamEklemeSayaci = 0;

        // 1. Olay dinleyici metot: Bildir
        static void Bildir(object e)
        {
            Console.WriteLine($"  -> [Bildir] Yeni eleman eklendi: {e}");
        }

        // 2. Olay dinleyici metot: SayacArtir (Lab Görevi 2)
        static void SayacArtir(object e)
        {
            toplamEklemeSayaci++;
            Console.WriteLine($"  -> [SayacArtir] '{e}' eklendi. Toplam ekleme sayacı: {toplamEklemeSayaci}");
        }

        static void Main(string[] args)
        {
            Console.OutputEncoding = System.Text.Encoding.UTF8;
            Console.WriteLine("=================================================================");
            Console.WriteLine("  HAFTA 10 - İSTİSNALAR, TEMSİLCİLER/OLAYLAR VE ŞABLON TİPLER");
            Console.WriteLine("=================================================================\n");

            // 1. Bölüm: Depo<int> ile Generic + Çoklu Temsilci (Multicast Event)
            Console.WriteLine("[1] Depo<int> Oluşturuluyor ve Çoklu Temsilci Bağlanıyor...");
            Depo<int> sayilar = new Depo<int>();
            sayilar.ElemanEklendi += Bildir;      // 1. metot bağla
            sayilar.ElemanEklendi += SayacArtir;  // 2. metot bağla (çoklu temsilci)

            sayilar.Ekle(10);
            sayilar.Ekle(20);
            sayilar.Ekle(30);
            Console.WriteLine($"Depo<int> güncel eleman sayısı: {sayilar.Sayi}\n");
            sayilar.Listele("Depo<int> Elemanları");
            Console.WriteLine();

            // Geçerli ve hatalı Getir / Sil denemeleri (Depo<int>)
            Console.WriteLine("[2] Depo<int> Üzerinde Getir, Sil ve İstisna Yönetimi Testleri:");
            try
            {
                Console.WriteLine($"  1. indeks Getir(1): {sayilar.Getir(1)}");
                int silinenSayi = sayilar.Sil(0);
                Console.WriteLine($"  0. indeks Sil(0) başarılı -> Silinen değer: {silinenSayi}");
                sayilar.Listele("Silme Sonrası Depo<int>");

                Console.WriteLine("  Hatalı erişim deneniyor -> sayilar.Getir(5)...");
                Console.WriteLine($"  5. indeks: {sayilar.Getir(5)}"); // IndeksDisiHatasi fırlatır!
            }
            catch (IndeksDisiHatasi hata)
            {
                Console.WriteLine($"  [CATCH] Depo<int> Hatası Yakalandı: {hata.Message}");
            }
            finally
            {
                Console.WriteLine("  [FINALLY] Depo<int> erişim bloğu tamamlandı.\n");
            }

            // 2. Bölüm: Depo<string> ile Aynı Sınıf, Farklı Tür + Çoklu Temsilci + Sil Hata Testi
            Console.WriteLine("[3] Depo<string> Oluşturuluyor (Aynı Generic Sınıf, Farklı Tür):");
            Depo<string> kelimeler = new Depo<string>();
            kelimeler.ElemanEklendi += Bildir;
            kelimeler.ElemanEklendi += SayacArtir;

            kelimeler.Ekle("merhaba");
            kelimeler.Ekle("nesne tabanlı programlama");
            kelimeler.Ekle("C# .NET 10");
            Console.WriteLine($"Depo<string> güncel eleman sayısı: {kelimeler.Sayi}\n");
            kelimeler.Listele("Depo<string> Elemanları");
            Console.WriteLine();

            Console.WriteLine("[4] Depo<string> Üzerinde Sil ve Hatalı Erişim Testleri:");
            try
            {
                string silinenKelime = kelimeler.Sil(1);
                Console.WriteLine($"  1. indeks Sil(1) başarılı -> Silinen kelime: \"{silinenKelime}\"");
                kelimeler.Listele("Silme Sonrası Depo<string>");

                Console.WriteLine("  Hatalı silme deneniyor -> kelimeler.Sil(-1)...");
                kelimeler.Sil(-1); // IndeksDisiHatasi fırlatır!
            }
            catch (IndeksDisiHatasi hata)
            {
                Console.WriteLine($"  [CATCH] Depo<string> Hatası Yakalandı: {hata.Message}");
            }
            finally
            {
                Console.WriteLine("  [FINALLY] Depo<string> erişim bloğu tamamlandı.");
            }

            Console.WriteLine("\n=================================================================");
            Console.WriteLine($"  ÖZET: Toplam tetiklenen ekleme olayı sayısı = {toplamEklemeSayaci}");
            Console.WriteLine("=================================================================");
        }
    }
}
