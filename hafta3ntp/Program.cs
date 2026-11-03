using System;

namespace Hafta3_Kutuphane
{
    class Program
    {
        static void Main(string[] args)
        {
            Kutuphane kutuphane = new Kutuphane();

            // Görev 2: En az 4 kitap ekleyin (iki overload'u da kullanın)
            // Overload 2: string, string
            kutuphane.KitapEkle("Suç ve Ceza", "Dostoyevski");
            kutuphane.KitapEkle("1984", "George Orwell");

            // Overload 1: Kitap nesnesi
            kutuphane.KitapEkle(new Kitap("Sefiller", "Victor Hugo"));
            kutuphane.KitapEkle(new Kitap("Simyacı", "Paulo Coelho"));

            // Görev 2: İki farklı üye oluşturun
            Uye uye1 = new Uye("Ayşe Yılmaz", 101);
            Uye uye2 = new Uye("Mehmet Demir", 102);

            // Başlangıç durumu
            Console.WriteLine("=== KÜTÜPHANE BAŞLANGIÇ DURUMU ===");
            kutuphane.KitaplariListele();
            Console.WriteLine($"Başlangıçta raftaki kitap sayısı: {kutuphane.RaftakiSayisi()}\n");

            // Görev 3: Birkaç ödünç verme / iade işlemi
            Console.WriteLine("=== ÖDÜNÇ VE İADE İŞLEMLERİ ===");
            kutuphane.OduncVer("Sefiller", uye1);
            kutuphane.OduncVer("1984", uye2);

            // Zaten ödünçte olan bir kitabı tekrar ödünç vermeyi deneme
            kutuphane.OduncVer("Sefiller", uye2);

            // Olmayan bir kitabı ödünç vermeyi deneyip uyarıyı gösterme
            kutuphane.OduncVer("Nutuk", uye1);

            // İade işlemi
            kutuphane.IadeAl("Sefiller");

            // Güncel durum listeleme
            Console.WriteLine("\n=== GÜNCEL KÜTÜPHANE DURUMU ===");
            kutuphane.KitaplariListele();

            // Görev 4: İşlemlerden sonra raftaki kitap sayısını ekrana yazdırma
            Console.WriteLine($"\nİşlemler sonrasında raftaki kitap sayısı: {kutuphane.RaftakiSayisi()}");
        }
    }
}
