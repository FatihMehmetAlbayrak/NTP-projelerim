import re
from PIL import Image, ImageDraw, ImageFont

FONT_CONSOLAS = r"C:\Windows\Fonts\consola.ttf"
FONT_CONSOLAS_BOLD = r"C:\Windows\Fonts\consolab.ttf"
FONT_SEGOE = r"C:\Windows\Fonts\segoeui.ttf"

# Colors for VS Code Dark+ Theme
C_BG = (30, 30, 30)
C_TAB_BG = (37, 37, 38)
C_ACTIVE_TAB = (30, 30, 30)
C_ACCENT_BLUE = (0, 122, 204)
C_BORDER = (50, 50, 50)
C_GUTTER_TEXT = (133, 133, 133)
C_TEXT = (212, 212, 212)
C_KEYWORD = (86, 156, 214)     # #569CD6
C_CONTROL = (197, 134, 192)    # #C586C0 (if, foreach, return)
C_TYPE = (78, 201, 176)        # #4EC9B0
C_METHOD = (220, 220, 170)     # #DCDCAA
C_STRING = (206, 145, 120)     # #CE9178
C_COMMENT = (106, 153, 85)     # #6A9955
C_NUMBER = (181, 206, 168)     # #B5CEA8

KEYWORDS = {
    "using", "namespace", "class", "static", "void", "string", "int", "double", 
    "bool", "new", "public", "var", "const", "private", "protected"
}
CONTROLS = {"if", "else", "foreach", "for", "while", "return", "in"}
TYPES = {
    "Console", "Program", "StringSplitOptions", "Array", "Regex", "Encoding", 
    "Math", "String", "Double", "Int32", "Boolean", "StringBuilder"
}
METHODS = {
    "WriteLine", "Write", "ReadLine", "Trim", "ToUpper", "ToLower", "Split", 
    "IndexOf", "Replace", "Substring", "Join", "Reverse", "Clone", "IsMatch", 
    "IsNullOrWhiteSpace", "MetinIstatistigiHesapla", "EPostaDogrula"
}

def tokenize_line(line):
    """Simple C# tokenizer for syntax highlighting"""
    tokens = []
    # Check comment first
    comment_idx = line.find("//")
    if comment_idx != -1:
        # Check if // is inside string
        in_str = False
        quote_char = None
        real_comment = -1
        for i, c in enumerate(line):
            if c in ('"', "'") and (i == 0 or line[i-1] != '\\'):
                if not in_str:
                    in_str = True
                    quote_char = c
                elif quote_char == c:
                    in_str = False
            elif not in_str and i < len(line) - 1 and line[i:i+2] == "//":
                real_comment = i
                break
        if real_comment != -1:
            code_part = line[:real_comment]
            comment_part = line[real_comment:]
            tokens.extend(tokenize_code(code_part))
            tokens.append((comment_part, C_COMMENT))
            return tokens

    return tokenize_code(line)

def tokenize_code(code):
    tokens = []
    # regex pattern for strings, numbers, identifiers, punctuation, spaces
    pattern = r'(\$?"(?:\\.|[^"\\])*"|@"(?:""|[^"])*"|\'[^\']*\')|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)|(\s+)|([^\w\s])'
    for match in re.finditer(pattern, code):
        s_str, s_num, s_word, s_space, s_punct = match.groups()
        if s_str:
            tokens.append((s_str, C_STRING))
        elif s_num:
            tokens.append((s_num, C_NUMBER))
        elif s_word:
            if s_word in CONTROLS:
                tokens.append((s_word, C_CONTROL))
            elif s_word in KEYWORDS:
                tokens.append((s_word, C_KEYWORD))
            elif s_word in TYPES:
                tokens.append((s_word, C_TYPE))
            elif s_word in METHODS:
                tokens.append((s_word, C_METHOD))
            else:
                tokens.append((s_word, C_TEXT))
        elif s_space:
            tokens.append((s_space, C_TEXT))
        elif s_punct:
            tokens.append((s_punct, C_TEXT))
    return tokens

def render_code_editor(file_name, code_lines, start_line_num, output_path, width=960):
    font_code = ImageFont.truetype(FONT_CONSOLAS, 15)
    font_tab = ImageFont.truetype(FONT_SEGOE, 13)
    
    line_height = 24
    tab_height = 38
    gutter_width = 56
    padding_x = 16
    padding_y = 12
    height = tab_height + padding_y * 2 + len(code_lines) * line_height

    im = Image.new("RGB", (width, height), C_BG)
    draw = ImageDraw.Draw(im)

    # 1. Tab Bar
    draw.rectangle([(0, 0), (width, tab_height)], fill=C_TAB_BG)
    tab_width = 240
    draw.rectangle([(0, 0), (tab_width, tab_height)], fill=C_ACTIVE_TAB)
    draw.rectangle([(0, 0), (tab_width, 2)], fill=C_ACCENT_BLUE)

    # Tab text (C# icon + filename)
    draw.text((16, 10), "C#", font=font_tab, fill=(78, 201, 176))
    draw.text((40, 10), file_name, font=font_tab, fill=(255, 255, 255))
    draw.text((tab_width - 24, 8), "×", font=font_tab, fill=(150, 150, 150))

    # Window control circles
    draw.ellipse([(width - 26, 12), (width - 14, 24)], fill=(232, 17, 35))
    draw.ellipse([(width - 48, 12), (width - 36, 24)], fill=(255, 185, 0))
    draw.ellipse([(width - 70, 12), (width - 58, 24)], fill=(0, 204, 106))

    # Outer border
    draw.rectangle([(0, 0), (width - 1, height - 1)], outline=C_BORDER)

    # 2. Code Lines
    curr_y = tab_height + padding_y
    for i, line in enumerate(code_lines):
        line_num = str(start_line_num + i)
        # Line number right aligned
        draw.text((gutter_width - 14 - len(line_num) * 8, curr_y), line_num, font=font_code, fill=C_GUTTER_TEXT)

        # Code tokens
        curr_x = gutter_width + padding_x
        tokens = tokenize_line(line)
        for text, color in tokens:
            draw.text((curr_x, curr_y), text, font=font_code, fill=color)
            # measure width
            bbox = font_code.getbbox(text)
            w = bbox[2] - bbox[0]
            curr_x += w

        curr_y += line_height

    im.save(output_path, "PNG")
    print(f"Code editor screenshot saved: {output_path}")

# =========================================================================
# CODE SNIPPETS FOR SCREENSHOTS
# =========================================================================

CODE_A = [
    "// 4. Uygulama — Bölüm A: Metin İşleme (String Metotları)",
    "string cumle = \"   Fırat Üniversitesi Yazılım Mühendisliği   \";",
    "Console.WriteLine($\"Orijinal : [{cumle}]\");",
    "",
    "string temiz = cumle.Trim();",
    "Console.WriteLine($\"Trim : [{temiz}]\");",
    "Console.WriteLine($\"Büyük : {temiz.ToUpper()}\");",
    "Console.WriteLine($\"Küçük : {temiz.ToLower()}\");",
    "Console.WriteLine($\"Uzunluk : {temiz.Length}\");",
    "",
    "string[] kelimeler = temiz.Split(' ');",
    "Console.WriteLine($\"Kelime sayısı : {kelimeler.Length}\");",
    "Console.WriteLine($\"'Yazılım' indeksi : {temiz.IndexOf(\"Yazılım\")}\");",
    "Console.WriteLine($\"Replace : {temiz.Replace(\"Yazılım\", \"Bilgisayar\")}\");",
    "Console.WriteLine($\"İlk 5 : {temiz.Substring(0, 5)}\");",
    "Console.WriteLine($\"Join : {string.Join(\"-\", kelimeler)}\");"
]

CODE_B = [
    "// 5. Uygulama — Bölüm B: Biçimlendirme (Format)",
    "double fiyat = 1234.5;",
    "Console.WriteLine($\"Binlik : {fiyat:N2}\");      // 1.234,50",
    "Console.WriteLine($\"Yüzde : {0.25:P0}\");        // %25",
    "Console.WriteLine($\"Para : {fiyat:C}\");          // ₺1.234,50 (sisteme göre)",
    "Console.WriteLine(string.Format(\"[{0,10}]\", \"sağ\"));  // sağa hizalı",
    "Console.WriteLine(string.Format(\"[{0,-10}]\", \"sol\")); // sola hizalı"
]

CODE_C = [
    "// 6. Kendi Göreviniz (Lab Teslimi) - Görev 1, 2 ve 3",
    "// GÖREV 1: Kullanıcı Girdisi ve Ters Birleştirme",
    "Console.Write(\"Lütfen bir cümle giriniz: \");",
    "string? kullaniciMetni = Console.ReadLine();",
    "if (string.IsNullOrWhiteSpace(kullaniciMetni)) {",
    "    kullaniciMetni = \"Fırat Üniversitesi Yazılım Mühendisliği Bölümü 2. Sınıf Öğrencisiyim\";",
    "}",
    "string[] girilenKelimeler = kullaniciMetni.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);",
    "Console.WriteLine($\"Kelime Sayısı : {girilenKelimeler.Length}\");",
    "Console.WriteLine($\"Büyük Harf    : {kullaniciMetni.ToUpper()}\");",
    "",
    "string[] tersKelimeler = (string[])girilenKelimeler.Clone();",
    "Array.Reverse(tersKelimeler);",
    "string tersBirlestirilmis = string.Join(\" \", tersKelimeler);",
    "Console.WriteLine($\"Ters Sıralı   : {tersBirlestirilmis}\");",
    "",
    "// GÖREV 2 & 3: Regex ile E-Posta Doğrulama Metodu",
    "public static bool EPostaDogrula(string eposta)",
    "{",
    "    if (string.IsNullOrWhiteSpace(eposta)) return false;",
    "    string desen = @\"^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$\";",
    "    return Regex.IsMatch(eposta.Trim(), desen);",
    "}"
]

CODE_D = [
    "// 9. Ödev: Gelecek Haftaya Hazırlık (Metin İstatistiği)",
    "public static void MetinIstatistigiHesapla(string paragraf)",
    "{",
    "    if (string.IsNullOrWhiteSpace(paragraf)) return;",
    "",
    "    // 1. Split ile kelime sayısı",
    "    string[] kelimeler = paragraf.Trim().Split(' ', StringSplitOptions.RemoveEmptyEntries);",
    "    int kelimeSayisi = kelimeler.Length;",
    "",
    "    // 2. Boşluksuz karakter sayısı",
    "    int karakterSayisi = paragraf.Replace(\" \", \"\").Length;",
    "",
    "    // 3. Foreach ile en uzun kelimeyi bulma",
    "    string enUzunKelime = \"\";",
    "    foreach (var k in kelimeler) {",
    "        string temizKelime = Regex.Replace(k, @\"[^\\w]\", \"\");",
    "        if (temizKelime.Length > enUzunKelime.Length) enUzunKelime = temizKelime;",
    "    }",
    "    Console.WriteLine($\"  Toplam Kelime Sayısı        : {kelimeSayisi}\");",
    "    Console.WriteLine($\"  Boşluksuz Karakter Sayısı   : {karakterSayisi}\");",
    "    Console.WriteLine($\"  En Uzun Kelime              : \\\"{enUzunKelime}\\\" ({enUzunKelime.Length} karakter)\");",
    "}"
]

CODE_FULL = [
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
    "            // Bölüm A: Metin İşleme",
    "            string cumle = \"   Fırat Üniversitesi Yazılım Mühendisliği   \";",
    "            string temiz = cumle.Trim();",
    "            string[] kelimeler = temiz.Split(' ');",
    "",
    "            // Bölüm B: Biçimlendirme",
    "            double fiyat = 1234.5;",
    "            Console.WriteLine($\"Binlik : {fiyat:N2} | Yüzde : {0.25:P0} | Para : {fiyat:C}\");",
    "",
    "            // Bölüm C: Lab Görevleri (Ters Sıralı Kelimeler ve Regex Doğrulama)",
    "            string[] tersKelimeler = (string[])kelimeler.Clone();",
    "            Array.Reverse(tersKelimeler);",
    "            Console.WriteLine($\"Ters Sıralı : {string.Join(\" \", tersKelimeler)}\");",
    "            bool gecerli = EPostaDogrula(\"fatih.albayrak@firat.edu.tr\");",
    "        }",
    "",
    "        public static bool EPostaDogrula(string eposta) =>",
    "            !string.IsNullOrWhiteSpace(eposta) && Regex.IsMatch(eposta.Trim(), @\"^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$\");",
    "    }",
    "}"
]

render_code_editor("Program.cs (Bölüm A)", CODE_A, 21, r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_a.png")
render_code_editor("Program.cs (Bölüm B)", CODE_B, 42, r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_b.png")
render_code_editor("Program.cs (Bölüm C)", CODE_C, 55, r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_c.png")
render_code_editor("Program.cs (Bölüm D)", CODE_D, 95, r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_d.png")
render_code_editor("Program.cs (Genel Yapı)", CODE_FULL, 1, r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_genel.png")
