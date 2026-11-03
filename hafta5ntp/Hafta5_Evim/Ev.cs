using System;
using System.Collections.Generic;

namespace Hafta5_Evim
{
    class Ev
    {
        private List<Kisi> uyeler = new List<Kisi>();

        public void UyeEkle(Kisi k)
        {
            uyeler.Add(k);
        }

        public void TumUyeleriYaz()
        {
            foreach (Kisi k in uyeler)
                k.BilgiYaz();
        }

        public double OrtalamaYas()
        {
            if (uyeler.Count == 0) return 0;
            int toplam = 0;
            foreach (Kisi k in uyeler)
                toplam += k.YasHesapla();
            return (double)toplam / uyeler.Count;
        }

        // Görev 2: En yaşlı üyeyi bulup döndüren metot
        public Kisi EnYasli()
        {
            if (uyeler.Count == 0) return null;

            Kisi enYasliKisi = uyeler[0];
            foreach (Kisi k in uyeler)
            {
                if (k.YasHesapla() > enYasliKisi.YasHesapla())
                {
                    enYasliKisi = k;
                }
            }
            return enYasliKisi;
        }
    }
}
