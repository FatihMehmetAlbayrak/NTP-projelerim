#define HATA_AYIKLAMA

using System;
using System.IO;

namespace Hafta11_Dosya
{
    class Program
    {
        // Bonus Görev 4: unsafe blokta gösterici (pointer) ile iki sayıyı takas eden metot
        unsafe static void Takas(int* a, int* b)
        {
            int gecici = *a;
            *a = *b;
            *b = gecici;
        }

        unsafe static void Main(string[] args)
        {
            Console.OutputEncoding = System.Text.Encoding.UTF8;
            Console.WriteLine("=================================================================");
            Console.WriteLine("  HAFTA 11 — DOSYA İŞLEMLERİ (I/O), ÖNİŞLEMCİ VE GÖSTERİCİLER");
            Console.WriteLine("=================================================================\n");

            string klasor = "Kayitlar";
            string dosya = Path.Combine(klasor, "gunluk.txt");

#if HATA_AYIKLAMA
            Console.WriteLine($"[DEBUG] Dosya yolu: {Path.GetFullPath(dosya)}");
#endif

            // Klasör yoksa oluştur
            if (!Directory.Exists(klasor))
            {
                Directory.CreateDirectory(klasor);
            }

            // Lab Görevi 1: File.Exists ile dosyanın daha önce var olup olmadığını kontrol et
            bool dosyaOncedenVardi = File.Exists(dosya);
            if (!dosyaOncedenVardi)
            {
                Console.WriteLine("İlk çalıştırma: Günlük dosyası henüz mevcut değil, yeni oluşturuluyor.");
            }
            else
            {
                Console.WriteLine("Mevcut günlük dosyası bulundu; yeni kayıt sonuna eklenecek.");
            }

            // Dosyaya ekleyerek yaz (true = sonuna ekle)
            using (StreamWriter yazici = new StreamWriter(dosya, true))
            {
                yazici.WriteLine($"{DateTime.Now:dd.MM.yyyy HH:mm:ss}: Program çalıştı.");
            }
            Console.WriteLine("Kayıt eklendi.\n");

            // Dosyadan satır satır oku
            Console.WriteLine("--- Günlük İçeriği ---");
            using (StreamReader okuyucu = new StreamReader(dosya))
            {
                string? satir;
                while ((satir = okuyucu.ReadLine()) != null)
                {
                    Console.WriteLine($"  {satir}");
                }
            }

            // Lab Görevi 2: Dosyadaki toplam satır sayısını (program kaç kez çalışmış) hesapla ve yazdır
            int toplamSatirSayisi = File.ReadAllLines(dosya).Length;
            Console.WriteLine($"\nToplam satır sayısı (Program çalışma adedi): {toplamSatirSayisi}");

            // Lab Görevi 3: #if HATA_AYIKLAMA bloğuna toplam satır sayısını yazan ikinci [DEBUG] satırı
#if HATA_AYIKLAMA
            Console.WriteLine($"[DEBUG] Dosyadaki toplam satır sayısı: {toplamSatirSayisi}");
#endif

            // Bonus Görev 4: Pointer (gösterici) ile takas işlemi
            Console.WriteLine("\n--- Bonus: Gösterici (Pointer) ile Değer Takası (unsafe) ---");
            int x = 15;
            int y = 42;
            Console.WriteLine($"  Takas öncesi -> x = {x}, y = {y}");
            Takas(&x, &y);
            Console.WriteLine($"  Takas sonrası -> x = {x}, y = {y}");

            Console.WriteLine("\n=================================================================");
        }
    }
}
