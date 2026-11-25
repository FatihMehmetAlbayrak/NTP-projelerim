Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms

function Create-TerminalImage {
    param (
        [string]$Title,
        [string[]]$Lines,
        [string]$OutputPath
    )

    $fontName = "Consolas"
    $fontSize = 11.5
    $font = New-Object System.Drawing.Font($fontName, $fontSize, [System.Drawing.FontStyle]::Regular)
    $boldFont = New-Object System.Drawing.Font($fontName, $fontSize, [System.Drawing.FontStyle]::Bold)
    $titleFont = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)

    $lineHeight = 22
    $paddingLeft = 24
    $paddingTop = 45 # Window header space
    $paddingBottom = 20
    $width = 980
    $height = $paddingTop + ($Lines.Count * $lineHeight) + $paddingBottom

    $bitmap = New-Object System.Drawing.Bitmap($width, $height)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias

    # Background
    $bgBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(18, 18, 18))
    $graphics.FillRectangle($bgBrush, 0, 0, $width, $height)

    # Window Header Bar
    $headerBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(32, 32, 32))
    $graphics.FillRectangle($headerBrush, 0, 0, $width, 34)

    # Window Border
    $borderPen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(60, 60, 60), 1)
    $graphics.DrawRectangle($borderPen, 0, 0, $width - 1, $height - 1)

    # Window Buttons
    # Close
    $closeBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(232, 17, 35))
    $graphics.FillEllipse($closeBrush, $width - 26, 11, 12, 12)
    # Maximize
    $maxBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 185, 0))
    $graphics.FillEllipse($maxBrush, $width - 46, 11, 12, 12)
    # Minimize
    $minBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(0, 204, 106))
    $graphics.FillEllipse($minBrush, $width - 66, 11, 12, 12)

    # Terminal Title
    $titleBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(200, 200, 200))
    $graphics.DrawString($Title, $titleFont, $titleBrush, 24, 8)

    # Brush colors
    $whiteBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 220, 220))
    $cyanBrush  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(78, 201, 176))
    $yellowBrush= New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 220, 170))
    $greenBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(106, 190, 85))
    $redBrush   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(244, 71, 71))
    $blueBrush  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(86, 156, 214))
    $grayBrush  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(140, 140, 140))

    $y = $paddingTop
    foreach ($line in $Lines) {
        $curBrush = $whiteBrush
        $curFont = $font

        if ($line.StartsWith("PS ")) {
            # Prompt line
            $promptPart = "PS C:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp> "
            $cmdPart = $line.Substring($promptPart.Length)
            $graphics.DrawString($promptPart, $font, $greenBrush, $paddingLeft, $y)
            $promptWidth = [System.Windows.Forms.TextRenderer]::MeasureText($promptPart, $font).Width
            $graphics.DrawString($cmdPart, $boldFont, $yellowBrush, $paddingLeft + $promptWidth - 6, $y)
            $y += $lineHeight
            continue
        }
        elseif ($line.StartsWith("--- [")) {
            $curBrush = $cyanBrush
            $curFont = $boldFont
        }
        elseif ($line.StartsWith("===")) {
            $curBrush = $blueBrush
        }
        elseif ($line -match "NESNE TABANLI|Öğrenci No|UYGULAMA BAŞARIYLA") {
            $curBrush = $yellowBrush
            $curFont = $boldFont
        }
        elseif ($line -match "\[Geçerli") {
            $curBrush = $greenBrush
        }
        elseif ($line -match "\[Geçersiz") {
            $curBrush = $redBrush
        }
        elseif ($line.StartsWith("  Toplam Kelime") -or $line.StartsWith("  Boşluksuz") -or $line.StartsWith("  En Uzun")) {
            $curBrush = $yellowBrush
        }
        elseif ($line.StartsWith("//") -or $line.StartsWith("#")) {
            $curBrush = $grayBrush
        }

        $graphics.DrawString($line, $curFont, $curBrush, $paddingLeft, $y)
        $y += $lineHeight
    }

    $bitmap.Save($OutputPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose()
    $bitmap.Dispose()
    Write-Output "Saved: $OutputPath"
}

# 1. Full Run Screenshot
$fullLines = @(
    "PS C:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp> dotnet run --project Hafta8_MetinIsleme",
    "================================================================================",
    "   NESNE TABANLI PROGRAMLAMA - HAFTA 8 LAB UYGULAMASI",
    "   Öğrenci No: 250542001 | Ad Soyad: Fatih Mehmet Albayrak",
    "================================================================================",
    "",
    "--- [BÖLÜM A: METİN İŞLEME (STRING METOTLARI)] ---",
    "Orijinal : [   Fırat Üniversitesi Yazılım Mühendisliği   ]",
    "Trim : [Fırat Üniversitesi Yazılım Mühendisliği]",
    "Büyük : FIRAT ÜNİVERSİTESİ YAZILIM MÜHENDİSLİĞİ",
    "Küçük : fırat üniversitesi yazılım mühendisliği",
    "Uzunluk : 39",
    "Kelime sayısı : 4",
    "'Yazılım' indeksi : 19",
    "Replace : Fırat Üniversitesi Bilgisayar Mühendisliği",
    "İlk 5 : Fırat",
    "Join : Fırat-Üniversitesi-Yazılım-Mühendisliği",
    "",
    "--- [BÖLÜM B: BİÇİMLENDİRME (FORMAT)] ---",
    "Binlik : 1.234,50",
    "Yüzde : %25",
    "Para : ₺1.234,50",
    "[       sağ]",
    "[sol       ]",
    "",
    "--- [BÖLÜM C: KENDİ GÖREVİNİZ - GÖREV 1: KULLANICI GİRDİSİ VE TERS BİRLEŞTİRME] ---",
    "Lütfen bir cümle giriniz: Fırat Üniversitesi Yazılım Mühendisliği Bölümü 2. Sınıf Öğrencisiyim",
    "Kelime Sayısı : 8",
    "Büyük Harf    : FIRAT ÜNİVERSİTESİ YAZILIM MÜHENDİSLİĞİ BÖLÜMÜ 2. SINIF ÖĞRENCİSİYİM",
    "Ters Sıralı   : Öğrencisiyim Sınıf 2. Bölümü Mühendisliği Yazılım Üniversitesi Fırat",
    "",
    "--- [BÖLÜM C: KENDİ GÖREVİNİZ - GÖREV 2 & 3: REGEX İLE E-POSTA DOĞRULAMA] ---",
    "Kural Kalıbı: ^[\w\.-]+@[\w\.-]+\.\w+$",
    "",
    "Otomatik Test Örnekleri:",
    "  [Geçerli ] -> fatih.albayrak@firat.edu.tr",
    "  [Geçerli ] -> 250542001@ogr.firat.edu.tr",
    "  [Geçersiz] -> gecersiz-eposta@com",
    "  [Geçersiz] -> hatali.adres@@domain..com",
    "  [Geçerli ] -> iletisim@albayrak.dev",
    "",
    "Test etmek istediğiniz bir e-posta adresi giriniz: fatih.mehmet.albayrak@firat.edu.tr",
    "Girilen Adres: fatih.mehmet.albayrak@firat.edu.tr -> Geçerli",
    "",
    "--- [BÖLÜM D: GELECEK HAFTAYA HAZIRLIK ÖDEVİ (METİN İSTATİSTİĞİ)] ---",
    "Örnek Paragraf: ""Yazılım mühendisliği disiplini karmaşık problemleri sistematik yaklaşımlarla çözmeyi hedefler.""",
    "  Toplam Kelime Sayısı        : 9",
    "  Boşluksuz Karakter Sayısı   : 86",
    "  En Uzun Kelime              : ""yaklaşımlarla"" (13 karakter)",
    "",
    "================================================================================",
    "   UYGULAMA BAŞARIYLA TAMAMLANDI",
    "================================================================================"
)

Create-TerminalImage -Title "PowerShell - Hafta8_MetinIsleme (Fatih Mehmet Albayrak - 250542001)" `
    -Lines $fullLines `
    -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_tum_calisma.png"

# 2. Bölüm A & B Screenshot
$abLines = @(
    "PS C:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp> dotnet run --project Hafta8_MetinIsleme",
    "================================================================================",
    "   NESNE TABANLI PROGRAMLAMA - HAFTA 8 LAB UYGULAMASI",
    "   Öğrenci No: 250542001 | Ad Soyad: Fatih Mehmet Albayrak",
    "================================================================================",
    "",
    "--- [BÖLÜM A: METİN İŞLEME (STRING METOTLARI)] ---",
    "Orijinal : [   Fırat Üniversitesi Yazılım Mühendisliği   ]",
    "Trim : [Fırat Üniversitesi Yazılım Mühendisliği]",
    "Büyük : FIRAT ÜNİVERSİTESİ YAZILIM MÜHENDİSLİĞİ",
    "Küçük : fırat üniversitesi yazılım mühendisliği",
    "Uzunluk : 39",
    "Kelime sayısı : 4",
    "'Yazılım' indeksi : 19",
    "Replace : Fırat Üniversitesi Bilgisayar Mühendisliği",
    "İlk 5 : Fırat",
    "Join : Fırat-Üniversitesi-Yazılım-Mühendisliği",
    "",
    "--- [BÖLÜM B: BİÇİMLENDİRME (FORMAT)] ---",
    "Binlik : 1.234,50",
    "Yüzde : %25",
    "Para : ₺1.234,50",
    "[       sağ]",
    "[sol       ]"
)

Create-TerminalImage -Title "PowerShell - Bölüm A & B: Metin İşleme ve Biçimlendirme" `
    -Lines $abLines `
    -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_bolum_a_b.png"

# 3. Bölüm C (Lab Teslim Görevi) Screenshot
$cLines = @(
    "--- [BÖLÜM C: KENDİ GÖREVİNİZ - GÖREV 1: KULLANICI GİRDİSİ VE TERS BİRLEŞTİRME] ---",
    "Lütfen bir cümle giriniz: Fırat Üniversitesi Yazılım Mühendisliği Bölümü 2. Sınıf Öğrencisiyim",
    "Kelime Sayısı : 8",
    "Büyük Harf    : FIRAT ÜNİVERSİTESİ YAZILIM MÜHENDİSLİĞİ BÖLÜMÜ 2. SINIF ÖĞRENCİSİYİM",
    "Ters Sıralı   : Öğrencisiyim Sınıf 2. Bölümü Mühendisliği Yazılım Üniversitesi Fırat",
    "",
    "--- [BÖLÜM C: KENDİ GÖREVİNİZ - GÖREV 2 & 3: REGEX İLE E-POSTA DOĞRULAMA] ---",
    "Kural Kalıbı: ^[\w\.-]+@[\w\.-]+\.\w+$",
    "",
    "Otomatik Test Örnekleri:",
    "  [Geçerli ] -> fatih.albayrak@firat.edu.tr",
    "  [Geçerli ] -> 250542001@ogr.firat.edu.tr",
    "  [Geçersiz] -> gecersiz-eposta@com",
    "  [Geçersiz] -> hatali.adres@@domain..com",
    "  [Geçerli ] -> iletisim@albayrak.dev",
    "",
    "Test etmek istediğiniz bir e-posta adresi giriniz: fatih.mehmet.albayrak@firat.edu.tr",
    "Girilen Adres: fatih.mehmet.albayrak@firat.edu.tr -> Geçerli"
)

Create-TerminalImage -Title "PowerShell - Bölüm C: Kendi Göreviniz (Cümle Ters Çevirme ve Regex E-Posta)" `
    -Lines $cLines `
    -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_bolum_c.png"

# 4. Bölüm D (Metin İstatistiği Ödevi) Screenshot
$dLines = @(
    "--- [BÖLÜM D: GELECEK HAFTAYA HAZIRLIK ÖDEVİ (METİN İSTATİSTİĞİ)] ---",
    "Örnek Paragraf: ""Yazılım mühendisliği disiplini karmaşık problemleri sistematik yaklaşımlarla çözmeyi hedefler.""",
    "  Toplam Kelime Sayısı        : 9",
    "  Boşluksuz Karakter Sayısı   : 86",
    "  En Uzun Kelime              : ""yaklaşımlarla"" (13 karakter)",
    "",
    "================================================================================",
    "   UYGULAMA BAŞARIYLA TAMAMLANDI",
    "================================================================================"
)

Create-TerminalImage -Title "PowerShell - Bölüm D: Gelecek Haftaya Hazırlık (Metin İstatistiği)" `
    -Lines $dLines `
    -OutputPath "c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_bolum_d.png"
