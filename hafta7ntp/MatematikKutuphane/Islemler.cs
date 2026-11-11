using System;

namespace MatematikKutuphane
{
    public class Islemler
    {
        public static int Topla(int a, int b)
        {
            return a + b;
        }

        public static long Faktoriyel(int n)
        {
            long sonuc = 1;
            for (int i = 2; i <= n; i++)
                sonuc *= i;
            return sonuc;
        }

        // Görev 2: Tabanın üssünü hesaplayan metot
        public static int Us(int taban, int us)
        {
            int sonuc = 1;
            for (int i = 0; i < us; i++)
                sonuc *= taban;
            return sonuc;
        }

        // Bölüm 9 (Ödev): Bir sayının asal olup olmadığını döndüren metot
        public static bool AsalMi(int n)
        {
            if (n < 2)
                return false;
            for (int i = 2; i * i <= n; i++)
            {
                if (n % i == 0)
                    return false;
            }
            return true;
        }
    }

    // Görev 3 & Bölüm 9: İç içe isim alanı (MatematikKutuphane.Ileri)
    namespace Ileri
    {
        public class IleriHesaplamalar
        {
            public static double Hipotenus(double a, double b)
            {
                return Math.Sqrt((a * a) + (b * b));
            }

            public static int Ebob(int a, int b)
            {
                while (b != 0)
                {
                    int gecici = b;
                    b = a % b;
                    a = gecici;
                }
                return a;
            }

            public static bool AsalMi(int n)
            {
                return Islemler.AsalMi(n);
            }
        }
    }
}

