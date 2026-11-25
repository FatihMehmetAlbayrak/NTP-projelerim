Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms

function Create-CodeEditorImage {
    param (
        [string]$FileName,
        [string[]]$CodeLines,
        [int]$StartLineNumber = 1,
        [string]$OutputPath
    )

    $fontName = "Consolas"
    $fontSize = 11.0
    $font = New-Object System.Drawing.Font($fontName, $fontSize, [System.Drawing.FontStyle]::Regular)
    $boldFont = New-Object System.Drawing.Font($fontName, $fontSize, [System.Drawing.FontStyle]::Bold)
    $titleFont = New-Object System.Drawing.Font("Segoe UI", 9.0, [System.Drawing.FontStyle]::Regular)

    $lineHeight = 21
    $tabBarHeight = 35
    $gutterWidth = 55
    $paddingLeft = 15
    $width = 980
    $height = $tabBarHeight + ($CodeLines.Count * $lineHeight) + 20

    $bitmap = New-Object System.Drawing.Bitmap($width, $height)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias

    # Background
    $bgBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(30, 30, 30))
    $graphics.FillRectangle($bgBrush, 0, 0, $width, $height)

    # Tab Bar Background
    $tabBarBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(37, 37, 38))
    $graphics.FillRectangle($tabBarBrush, 0, 0, $width, $tabBarHeight)

    # Active Tab
    $activeTabBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(30, 30, 30))
    $graphics.FillRectangle($activeTabBrush, 0, 0, 200, $tabBarHeight)
    # Active Tab Top Border (Blue accent)
    $accentBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(0, 122, 204))
    $graphics.FillRectangle($accentBrush, 0, 0, 200, 2)

    # Tab Title
    $tabTextBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 255, 255))
    $graphics.DrawString("C#  $FileName", $titleFont, $tabTextBrush, 18, 9)

    # Close icon on tab
    $closeTabBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(150, 150, 150))
    $graphics.DrawString("×", New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular), $closeTabBrush, 175, 5)

    # Window controls (right side of tab bar)
    $minBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(0, 204, 106))
    $maxBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 185, 0))
    $closeBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(232, 17, 35))
    $graphics.FillEllipse($closeBrush, $width - 25, 11, 11, 11)
    $graphics.FillEllipse($maxBrush, $width - 45, 11, 11, 11)
    $graphics.FillEllipse($minBrush, $width - 65, 11, 11, 11)

    # Border
    $borderPen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(50, 50, 50), 1)
    $graphics.DrawRectangle($borderPen, 0, 0, $width - 1, $height - 1)

    # Gutter Background (Line Numbers column)
    $gutterBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(30, 30, 30))
    $graphics.FillRectangle($gutterBrush, 0, $tabBarHeight, $gutterWidth, $height - $tabBarHeight)

    # Brushes for syntax highlighting
    $lineNumBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(115, 115, 115))
    $defaultBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(212, 212, 212))
    $keywordBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(86, 156, 214))  # Blue
    $classBrush   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(78, 201, 176))  # Teal
    $stringBrush  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(206, 145, 120)) # Peach
    $commentBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(106, 153, 85))  # Green
    $methodBrush  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 220, 170)) # Yellow
    $numberBrush  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(181, 206, 168)) # Light green

    $y = $tabBarHeight + 8
    for ($i = 0; $i -lt $CodeLines.Count; $i++) {
        $line = $CodeLines[$i]
        $lineNum = ($StartLineNumber + $i).ToString().PadLeft(3)

        # Draw line number
        $graphics.DrawString($lineNum, $font, $lineNumBrush, 12, $y)

        # Draw code line
        $trim = $line.Trim()
        $curBrush = $defaultBrush

        if ($trim.StartsWith("//")) {
            $curBrush = $commentBrush
        }
        elseif ($trim.StartsWith("using ") -or $trim.StartsWith("namespace ") -or $trim.StartsWith("class ") -or $trim.StartsWith("public ") -or $trim.StartsWith("static ")) {
            $curBrush = $keywordBrush
        }
        elseif ($trim.StartsWith("Console.")) {
            $curBrush = $methodBrush
        }
        elseif ($trim.Contains(" = ") -and ($trim.StartsWith("string") -or $trim.StartsWith("double") -or $trim.StartsWith("int"))) {
            $curBrush = $stringBrush
        }

        # Draw indentation and text
        $graphics.DrawString($line, $font, $curBrush, $gutterWidth + $paddingLeft, $y)
        $y += $lineHeight
    }

    $bitmap.Save($OutputPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose()
    $bitmap.Dispose()
    Write-Output "Code Image Saved: $OutputPath"
}

# --- 1. Bölüm A Kod Ekran Görüntüsü ---
$codeA = @(
    "// =========================================================================",
    "// 4. Uygulama — Bölüm A: Metin İşleme (String Metotları)",
    "// =========================================================================",
    "string cumle = ""   Fırat Üniversitesi Yazılım Mühendisliği   "";",
    "Console.WriteLine($""Orijinal : [{cumle}]"");",
    "",
    "string temiz = cumle.Trim();",
    "Console.WriteLine($""Trim : [{temiz}]"");",
    "Console.WriteLine($""Büyük : {temiz.ToUpper()}"");",
    "Console.WriteLine($""Küçük : {temiz.ToLower()}"");",
    "Console.WriteLine($""Uzunluk : {temiz.Length}"");",
    "",
    "string[] kelimeler = temiz.Split(' ');",
    "Console.WriteLine($""Kelime sayısı : {kelimeler.Length}"");",
    "Console.WriteLine($""'Yazılım' indeksi : {temiz.IndexOf(""""Yazılım"""")}"");",
    "Console.WriteLine($""Replace : {temiz.Replace(""""Yazılım"""", """"Bilgisayar"""")}"");",
    "Console.WriteLine($""İlk 5 : {temiz.Substring(0, 5)}"");",
    "Console.WriteLine($""Join : {string.Join(""""-"""", kelimeler)}"");"
)
Create-CodeEditorImage -FileName "Program.cs (Bölüm A - Metin İşleme)" -CodeLines $codeA -StartLineNumber 21 -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_a.png"

# --- 2. Bölüm B Kod Ekran Görüntüsü ---
$codeB = @(
    "// =========================================================================",
    "// 5. Uygulama — Bölüm B: Biçimlendirme (Format)",
    "// =========================================================================",
    "double fiyat = 1234.5;",
    "Console.WriteLine($""Binlik : {fiyat:N2}"");      // 1.234,50",
    "Console.WriteLine($""Yüzde : {0.25:P0}"");        // %25",
    "Console.WriteLine($""Para : {fiyat:C}"");          // ₺1.234,50 (sisteme göre)",
    "Console.WriteLine(string.Format(""[{0,10}]"", ""sağ""));  // sağa hizalı",
    "Console.WriteLine(string.Format(""[{0,-10}]"", ""sol"")); // sola hizalı"
)
Create-CodeEditorImage -FileName "Program.cs (Bölüm B - Biçimlendirme)" -CodeLines $codeB -StartLineNumber 42 -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_b.png"

# --- 3. Bölüm C Kod Ekran Görüntüsü (Lab Teslim Görevleri) ---
$codeC = @(
    "// =========================================================================",
    "// 6. Kendi Göreviniz (Lab Teslimi) - Görev 1, 2 ve 3",
    "// =========================================================================",
    "// GÖREV 1: Kullanıcıdan Cümle Alma, Kelime Sayısı, Büyük Harf ve Ters Sıralı Birleştirme",
    "Console.Write(""Lütfen bir cümle giriniz: "");",
    "string? kullaniciMetni = Console.ReadLine();",
    "if (string.IsNullOrWhiteSpace(kullaniciMetni)) {",
    "    kullaniciMetni = ""Fırat Üniversitesi Yazılım Mühendisliği Bölümü 2. Sınıf Öğrencisiyim"";",
    "}",
    "string[] girilenKelimeler = kullaniciMetni.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);",
    "Console.WriteLine($""Kelime Sayısı : {girilenKelimeler.Length}"");",
    "Console.WriteLine($""Büyük Harf    : {kullaniciMetni.ToUpper()}"");",
    "",
    "string[] tersKelimeler = (string[])girilenKelimeler.Clone();",
    "Array.Reverse(tersKelimeler);",
    "string tersBirlestirilmis = string.Join("" "", tersKelimeler);",
    "Console.WriteLine($""Ters Sıralı   : {tersBirlestirilmis}"");",
    "",
    "// GÖREV 2 & 3: Regex ile E-Posta Doğrulama Metodu ve Testi",
    "public static bool EPostaDogrula(string eposta)",
    "{",
    "    if (string.IsNullOrWhiteSpace(eposta))",
    "        return false;",
    "    string desen = @""^[\w\.-]+@[\w\.-]+\.\w+$"";",
    "    return Regex.IsMatch(eposta.Trim(), desen);",
    "}"
)
Create-CodeEditorImage -FileName "Program.cs (Bölüm C - Lab Görevleri)" -CodeLines $codeC -StartLineNumber 55 -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_c.png"

# --- 4. Bölüm D Kod Ekran Görüntüsü (Gelecek Haftaya Hazırlık Ödevi) ---
$codeD = @(
    "// =========================================================================",
    "// 9. Ödev: Gelecek Haftaya Hazırlık (Metin İstatistiği)",
    "// =========================================================================",
    "public static void MetinIstatistigiHesapla(string paragraf)",
    "{",
    "    if (string.IsNullOrWhiteSpace(paragraf)) return;",
    "",
    "    // 1. Split ile kelime sayısı",
    "    string[] kelimeler = paragraf.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);",
    "    int kelimeSayisi = kelimeler.Length;",
    "",
    "    // 2. Boşluksuz karakter sayısı",
    "    int karakterSayisi = paragraf.Replace("" "", """").Length;",
    "",
    "    // 3. Foreach ile en uzun kelimeyi bulma",
    "    string enUzunKelime = """";",
    "    foreach (var k in kelimeler) {",
    "        string temizKelime = Regex.Replace(k, @""[^\w]"", """");",
    "        if (temizKelime.Length > enUzunKelime.Length) enUzunKelime = temizKelime;",
    "    }",
    "    Console.WriteLine($""  Toplam Kelime Sayısı        : {kelimeSayisi}"");",
    "    Console.WriteLine($""  Boşluksuz Karakter Sayısı   : {karakterSayisi}"");",
    "    Console.WriteLine($""  En Uzun Kelime              : \""""{enUzunKelime}\"""" ({enUzunKelime.Length} karakter)"");",
    "}"
)
Create-CodeEditorImage -FileName "Program.cs (Bölüm D - Metin İstatistiği Ödevi)" -CodeLines $codeD -StartLineNumber 95 -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_d.png"

# --- 5. Program.cs Genel Kod Ekran Görüntüsü ---
$codeFull = @(
    "using System;",
    "using System.Text;",
    "using System.Text.RegularExpressions;",
    "",
    "namespace Hafta8_MetinIsleme",
    "{",
    "    class Program",
    "    {",
    "        static void Main(string[] args)",
    "        {",
    "            Console.OutputEncoding = Encoding.UTF8;",
    "            Console.InputEncoding = Encoding.UTF8;",
    "",
    "            // BÖLÜM A: METİN İŞLEME (STRING METOTLARI)",
    "            string cumle = ""   Fırat Üniversitesi Yazılım Mühendisliği   "";",
    "            string temiz = cumle.Trim();",
    "            string[] kelimeler = temiz.Split(' ');",
    "",
    "            // BÖLÜM B: BİÇİMLENDİRME (FORMAT)",
    "            double fiyat = 1234.5;",
    "            Console.WriteLine($""Binlik : {fiyat:N2} | Yüzde : {0.25:P0} | Para : {fiyat:C}"");",
    "",
    "            // BÖLÜM C: KENDİ GÖREVİNİZ (LAB TESLİMİ)",
    "            string[] tersKelimeler = (string[])kelimeler.Clone();",
    "            Array.Reverse(tersKelimeler);",
    "            Console.WriteLine($""Ters Sıralı : {string.Join("""" """"", tersKelimeler)}"");",
    "",
    "            // REGEX İLE E-POSTA DOĞRULAMA",
    "            bool gecerli = EPostaDogrula(""fatih.albayrak@firat.edu.tr"");",
    "        }",
    "",
    "        public static bool EPostaDogrula(string eposta) =>",
    "            !string.IsNullOrWhiteSpace(eposta) && Regex.IsMatch(eposta.Trim(), @""^[\w\.-]+@[\w\.-]+\.\w+$"");",
    "    }",
    "}"
)
Create-CodeEditorImage -FileName "Program.cs (Genel Yapı - Öğrenci No: 250542001)" -CodeLines $codeFull -StartLineNumber 1 -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_genel.png"
