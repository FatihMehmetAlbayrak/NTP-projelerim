using System;
using System.Text;

namespace Hafta9_Sekiller
{
    interface ICizilebilir
    {
        void Ciz(); // gövdesi yok - uygulayan sınıf doldurur
    }

    abstract class Sekil
    {
        public string Ad { get; set; }

        public Sekil(string ad)
        {
            Ad = ad;
        }

        public abstract double Alan(); // özet metot - gövdesi yok

        public virtual void Bilgi() // sanal metot
        {
            Console.WriteLine($"{Ad} - Alan: {Alan():F2}");
        }
    }

    class Daire : Sekil, ICizilebilir
    {
        public double YariCap { get; set; }

        public Daire(double r) : base("Daire")
        {
            YariCap = r;
        }

        public override double Alan()
        {
            return Math.PI * YariCap * YariCap;
        }

        public void Ciz()
        {
            Console.WriteLine("O (daire çiziliyor)");
        }
    }

    class Dikdortgen : Sekil, ICizilebilir
    {
        public double En { get; set; }
        public double Boy { get; set; }

        public Dikdortgen(double en, double boy) : base("Dikdörtgen")
        {
            En = en;
            Boy = boy;
        }

        public override double Alan()
        {
            return En * Boy;
        }

        public override void Bilgi() // sanal metodu yeniden yazıyoruz
        {
            Console.WriteLine($"{Ad} ({En}x{Boy}) - Alan: {Alan():F2}");
        }

        public void Ciz()
        {
            Console.WriteLine("[] (dikdörtgen çiziliyor)");
        }
    }

    class Ucgen : Sekil, ICizilebilir
    {
        public double Taban { get; set; }
        public double Yukseklik { get; set; }

        public Ucgen(double taban, double yukseklik) : base("Üçgen")
        {
            Taban = taban;
            Yukseklik = yukseklik;
        }

        public override double Alan()
        {
            return Taban * Yukseklik / 2.0;
        }

        public override void Bilgi() // sanal metodu yeniden yazıyoruz
        {
            Console.WriteLine($"{Ad} (Taban: {Taban}, Yükseklik: {Yukseklik}) - Alan: {Alan():F2}");
        }

        public void Ciz()
        {
            Console.WriteLine("/\\ (üçgen çiziliyor)");
        }
    }

    class Program
    {
        static void ToplamAlanYazdir(Sekil[] sekiller)
        {
            double toplam = 0;
            foreach (Sekil s in sekiller)
            {
                toplam += s.Alan();
            }
            Console.WriteLine($"Tüm Şekillerin Toplam Alanı: {toplam:F2}");
        }

        static void Main(string[] args)
        {
            Console.OutputEncoding = Encoding.UTF8;

            Sekil[] sekiller =
            {
                new Daire(5),
                new Dikdortgen(4, 6),
                new Ucgen(6, 4)
            };

            foreach (Sekil s in sekiller)
            {
                s.Bilgi(); // nesnenin gerçek türüne göre çalışır
                if (s is ICizilebilir ciz)
                    ciz.Ciz();
            }

            Console.WriteLine(new string('-', 40));
            ToplamAlanYazdir(sekiller);
        }
    }
}
