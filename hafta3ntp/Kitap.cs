namespace Hafta3_Kutuphane
{
    class Kitap
    {
        public string Ad { get; set; }
        public string Yazar { get; set; }
        public bool OduncteMi { get; set; }

        public Kitap(string ad, string yazar)
        {
            Ad = ad;
            Yazar = yazar;
            OduncteMi = false;
        }
    }
}
