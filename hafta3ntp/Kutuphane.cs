using System;
using System.Collections.Generic;

namespace Hafta3_Kutuphane
{
    class Kutuphane
    {
        private List<Kitap> kitaplar = new List<Kitap>();

        // Overload 1: hazır Kitap nesnesi ekle
        public void KitapEkle(Kitap kitap)
        {
            kitaplar.Add(kitap);
        }

        // Overload 2: ad ve yazar ver, kitabı burada oluştur
        public void KitapEkle(string ad, string yazar)
        {
            kitaplar.Add(new Kitap(ad, yazar));
        }

        public void KitaplariListele()
        {
            Console.WriteLine("--- KITAPLAR ---");
            foreach (Kitap k in kitaplar)
            {
                string durum = k.OduncteMi ? "(oduncte)" : "(rafta)";
                Console.WriteLine($"{k.Ad} - {k.Yazar} {durum}");
            }
        }

        public void OduncVer(string kitapAdi, Uye uye)
        {
            foreach (Kitap k in kitaplar)
            {
                if (k.Ad == kitapAdi)
                {
                    if (k.OduncteMi)
                    {
                        Console.WriteLine($"'{k.Ad}' zaten odunçte.");
                    }
                    else
                    {
                        k.OduncteMi = true;
                        Console.WriteLine($"'{k.Ad}', {uye.Ad} adli uyeye verildi.");
                    }
                    return;
                }
            }
            Console.WriteLine($"'{kitapAdi}' bulunamadi.");
        }

        public void IadeAl(string kitapAdi)
        {
            foreach (Kitap k in kitaplar)
            {
                if (k.Ad == kitapAdi)
                {
                    k.OduncteMi = false;
                    Console.WriteLine($"'{k.Ad}' iade alindi.");
                    return;
                }
            }
            Console.WriteLine($"'{kitapAdi}' bulunamadi.");
        }

        // Lab Görevi 1: Ödünçte olmayan (raftaki) kitap sayısını döndüren metot
        public int RaftakiSayisi()
        {
            int sayac = 0;
            foreach (Kitap k in kitaplar)
            {
                if (!k.OduncteMi)
                {
                    sayac++;
                }
            }
            return sayac;
        }
    }
}
