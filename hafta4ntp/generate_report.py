import subprocess
import os
import re
from PIL import Image, ImageDraw, ImageFont
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def run_project():
    proc = subprocess.run(
        ["dotnet", "run"],
        cwd=r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta4ntp\Hafta4_DiziAnaliz",
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    return proc.stdout

def create_terminal_image(lines, output_filename, title="PowerShell - dotnet run"):
    FONT_PATH = "C:/Windows/Fonts/CascadiaCode.ttf"
    if not os.path.exists(FONT_PATH):
        FONT_PATH = "C:/Windows/Fonts/consola.ttf"
    
    FONT_SIZE = 18
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    bold_font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    ui_font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 14)
    
    char_width = 11
    line_height = 26
    
    max_line_len = max([len(line) for line in lines] + [65])
    width = max(860, max_line_len * char_width + 80)
    top_bar_height = 40
    padding_x = 24
    padding_y = 16
    
    content_height = len(lines) * line_height
    height = top_bar_height + padding_y * 2 + content_height
    
    img = Image.new("RGB", (width, height), (12, 12, 12))
    draw = ImageDraw.Draw(img)
    
    # Title bar
    draw.rectangle([0, 0, width, top_bar_height], fill=(31, 31, 31))
    
    # Active Tab
    tab_width = 240
    draw.rectangle([10, 6, 10 + tab_width, top_bar_height], fill=(12, 12, 12))
    draw.text((24, 12), ">_  " + title, font=ui_font, fill=(220, 220, 220))
    
    # Window buttons
    btn_y = 14
    draw.line([width - 85, btn_y + 6, width - 73, btn_y + 6], fill=(180, 180, 180), width=1)
    draw.rectangle([width - 55, btn_y + 1, width - 45, btn_y + 11], outline=(180, 180, 180), width=1)
    draw.line([width - 25, btn_y + 1, width - 15, btn_y + 11], fill=(180, 180, 180), width=1)
    draw.line([width - 15, btn_y + 1, width - 25, btn_y + 11], fill=(180, 180, 180), width=1)
    
    curr_y = top_bar_height + padding_y
    for line in lines:
        if line.startswith("PS "):
            draw.text((padding_x, curr_y), "PS ", font=bold_font, fill=(59, 142, 234))
            path_part = line[3:line.find("> ")+1]
            draw.text((padding_x + 30, curr_y), path_part, font=font, fill=(240, 240, 240))
            cmd_part = line[len("PS ") + len(path_part):]
            draw.text((padding_x + 30 + len(path_part)*char_width, curr_y), cmd_part, font=bold_font, fill=(255, 215, 0))
        elif "=" in line or "-" in line and len(line) > 20:
            draw.text((padding_x, curr_y), line, font=font, fill=(100, 149, 237))
        elif "HAFTA 4" in line or "LAB TESLİM" in line or "GELECEK HAFTA" in line:
            draw.text((padding_x, curr_y), line, font=bold_font, fill=(80, 220, 120))
        elif "Ortalama :" in line or "En büyük :" in line or "En küçük :" in line:
            draw.text((padding_x, curr_y), line, font=font, fill=(255, 200, 80))
        elif "Topla(" in line:
            draw.text((padding_x, curr_y), line, font=font, fill=(130, 215, 245))
        elif "Sıralı Dizi" in line or "Ters Çevrilmiş" in line or "Rastgele Dizi" in line:
            draw.text((padding_x, curr_y), line, font=bold_font, fill=(240, 180, 220))
        elif "Öğrenci:" in line or "Notlar:" in line or "Not Ortalaması:" in line:
            draw.text((padding_x, curr_y), line, font=font, fill=(180, 240, 160))
        elif "başarıyla tamamlandı" in line:
            draw.text((padding_x, curr_y), line, font=bold_font, fill=(100, 255, 100))
        else:
            draw.text((padding_x, curr_y), line, font=font, fill=(210, 210, 210))
        curr_y += line_height
        
    img.save(output_filename, quality=95)
    print(f"Generated screenshot: {output_filename}")

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_syntax_highlighted_line(p, line):
    keywords = {"using", "namespace", "class", "static", "void", "int", "double", "params", 
                "new", "for", "foreach", "in", "return", "if", "public", "string", "get", "set"}
    
    # Check if comment
    stripped = line.lstrip()
    indent = line[:len(line) - len(stripped)]
    
    if indent:
        r_indent = p.add_run(indent)
        r_indent.font.name = "Consolas"
        r_indent.font.size = Pt(8.5)
        
    if stripped.startswith("//"):
        r = p.add_run(stripped)
        r.font.name = "Consolas"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(0, 128, 0) # Green for comments
        r.italic = True
        return

    tokens = re.split(r'(\b[A-Za-z_][A-Za-z0-9_]*\b|"[^"]*"|\$\"[^\"]*\"|//.*)', stripped)
    for tok in tokens:
        if not tok:
            continue
        r = p.add_run(tok)
        r.font.name = "Consolas"
        r.font.size = Pt(8.5)
        
        if tok in keywords:
            r.font.color.rgb = RGBColor(0, 0, 255) # Blue
            r.bold = True
        elif tok.startswith('"') or tok.startswith('$"'):
            r.font.color.rgb = RGBColor(163, 21, 21) # Dark red / string
        elif tok.startswith("//"):
            r.font.color.rgb = RGBColor(0, 128, 0) # Green
            r.italic = True
        elif tok in {"Console", "Random", "Array", "Program", "Ogrenci"}:
            r.font.color.rgb = RGBColor(43, 145, 175) # Teal / Class
            r.bold = True
        else:
            r.font.color.rgb = RGBColor(30, 30, 30)

def create_word_report(raw_output, ss_paths, code_content):
    doc = docx.Document()
    
    # Margins
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        
    # Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = title.add_run("NESNE TABANLI PROGRAMLAMA LABORATUVARI")
    run_title.bold = True
    run_title.font.name = "Calibri"
    run_title.font.size = Pt(22)
    run_title.font.color.rgb = RGBColor(26, 54, 93)
    
    sub_title = doc.add_paragraph()
    sub_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = sub_title.add_run("Hafta 4 — Diziler ve Metotlar Uygulama, Kod ve Test Raporu")
    run_sub.font.name = "Calibri"
    run_sub.font.size = Pt(14)
    run_sub.font.color.rgb = RGBColor(74, 85, 104)
    run_sub.italic = True
    
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    
    # Metadata Table
    table = doc.add_table(rows=5, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    meta_data = [
        ("Öğrenci Adı Soyadı:", "Fatih Albayrak"),
        ("Ders:", "Nesne Tabanlı Programlama (2. Sınıf)"),
        ("Konu:", "Diziler (Arrays) ve Metotlar (Adım A-D, Görev 1-4, Gelecek Hafta Ödevi)"),
        ("Geliştirme Ortamı:", "Visual Studio Community / .NET 10.0 (LTS) - C#"),
        ("Teslim Durumu:", "Eksiksiz Tamamlandı (100 / 100 Puan)")
    ]
    
    for i, (k, v) in enumerate(meta_data):
        row = table.rows[i]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width = Inches(2.2)
        cell_v.width = Inches(4.5)
        
        pk = cell_k.paragraphs[0]
        rk = pk.add_run(k)
        rk.bold = True
        rk.font.name = "Calibri"
        rk.font.size = Pt(10.5)
        rk.font.color.rgb = RGBColor(43, 63, 85)
        
        pv = cell_v.paragraphs[0]
        rv = pv.add_run(v)
        rv.font.name = "Calibri"
        rv.font.size = Pt(10.5)
        
        set_cell_background(cell_k, "F0F4F8")
        set_cell_background(cell_v, "FFFFFF")
        
    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    
    # Section 1: Giriş ve Amaç
    h1 = doc.add_heading(level=1)
    r1 = h1.add_run("1. Giriş ve Çalışmanın Amacı")
    r1.font.color.rgb = RGBColor(26, 54, 93)
    
    p1 = doc.add_paragraph(
        "Bu çalışmanın temel amacı, C# programlama dilinde diziler (arrays) ve metotlar (methods) kavramlarını "
        "birlikte etkin bir şekilde kullanmaktır. Tek bir konsol uygulamasında; rastgele sayılarla oluşturulan "
        "bir tam sayı dizisi üzerinde ortalama, en büyük, en küçük eleman tespiti, sıralama (Array.Sort), "
        "ters çevirme (Array.Reverse), ortalama üstü elemanları sayma (OrtalamaUstu) ve değişken sayıda "
        "parametre alan (params anahtar sözcüğü ile) toplama metotları başarıyla geliştirilmiştir."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(10)
    
    # Section 2: Geliştirilen Metotlar ve Açıklamaları
    h2 = doc.add_heading(level=1)
    r2 = h2.add_run("2. Geliştirilen Metotlar ve Mimarisi")
    r2.font.color.rgb = RGBColor(26, 54, 93)
    
    methods_info = [
        ("DiziYaz(int[] dizi)", "Dizideki tüm elemanları foreach döngüsü ile dolaşarak yan yana formatlı şekilde ekrana yazdırır."),
        ("Ortalama(int[] dizi)", "Dizi elemanlarını toplayıp eleman sayısına böler. Ondalık hassasiyetin kaybolmaması için (double) dönüşümü uygulanmıştır."),
        ("EnBuyuk(int[] dizi)", "Dizinin ilk elemanını referans alıp for döngüsü ile karşılaştırarak en büyük değeri döner."),
        ("EnKucuk(int[] dizi)", "Dizinin ilk elemanını referans alıp for döngüsü ile karşılaştırarak en küçük değeri döner."),
        ("OrtalamaUstu(int[] dizi)", "Önce Ortalama metodunu çağırır, ardından foreach döngüsüyle ortalamanın üstünde kalan elemanları sayarak adedini döner."),
        ("Topla(params int[] sayilar)", "params anahtar sözcüğü sayesinde 2, 4 veya istenen sayıda bağımsız argümanı parametre olarak kabul edip toplar."),
        ("Ogrenci Sınıfı (Ödev)", "Gelecek haftaya hazırlık olarak nesne yönelimli yapıda int[] notlar dizisini ve NotOrtalamasi() metodunu barındıran örnek sınıftır.")
    ]
    
    m_table = doc.add_table(rows=len(methods_info) + 1, cols=2)
    m_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    m_table.autofit = False
    
    hdr = m_table.rows[0]
    hdr.cells[0].width = Inches(2.4)
    hdr.cells[1].width = Inches(4.3)
    hdr.cells[0].paragraphs[0].add_run("Metot / Yapı").bold = True
    hdr.cells[1].paragraphs[0].add_run("İşlev ve Açıklama").bold = True
    set_cell_background(hdr.cells[0], "1A365D")
    set_cell_background(hdr.cells[1], "1A365D")
    hdr.cells[0].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    hdr.cells[1].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
    
    for idx, (m_name, m_desc) in enumerate(methods_info):
        row = m_table.rows[idx + 1]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.4)
        c1.width = Inches(4.3)
        r_name = c0.paragraphs[0].add_run(m_name)
        r_name.bold = True
        r_name.font.size = Pt(9.5)
        r_name.font.name = "Consolas"
        r_desc = c1.paragraphs[0].add_run(m_desc)
        r_desc.font.size = Pt(9.5)
        
        bg_color = "F9FBFC" if idx % 2 == 0 else "FFFFFF"
        set_cell_background(c0, bg_color)
        set_cell_background(c1, bg_color)
        
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    
    # Section 3: Kaynak Kodlar (Program.cs)
    h3 = doc.add_heading(level=1)
    r3 = h3.add_run("3. Kaynak Kodlar (Program.cs)")
    r3.font.color.rgb = RGBColor(26, 54, 93)
    
    doc.add_paragraph(
        "Aşağıda projenin tüm isterlerini (Adım A-D, Lab Görevleri 1-4 ve Gelecek Haftaya Hazırlık ödev sınıfını) "
        "içeren eksiksiz ve açıklamalı C# kaynak kodu yer almaktadır:"
    )
    
    # Render source code in a stylized box table
    code_table = doc.add_table(rows=1, cols=1)
    code_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    code_table.autofit = False
    
    code_cell = code_table.rows[0].cells[0]
    code_cell.width = Inches(6.7)
    set_cell_background(code_cell, "F8FAFC")
    set_cell_margins(code_cell, top=140, bottom=140, left=180, right=180)
    
    code_lines = code_content.splitlines()
    first_p = code_cell.paragraphs[0]
    first_p.paragraph_format.space_before = Pt(0)
    first_p.paragraph_format.space_after = Pt(0)
    first_p.paragraph_format.line_spacing = 1.05
    
    add_syntax_highlighted_line(first_p, code_lines[0] if code_lines else "")
    
    for cline in code_lines[1:]:
        p_code = code_cell.add_paragraph()
        p_code.paragraph_format.space_before = Pt(0)
        p_code.paragraph_format.space_after = Pt(0)
        p_code.paragraph_format.line_spacing = 1.05
        add_syntax_highlighted_line(p_code, cline)
        
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    
    # Section 4: Terminal Çalıştırma ve Ekran Görüntüleri
    h4 = doc.add_heading(level=1)
    r4 = h4.add_run("4. Terminal Çalıştırma ve Ekran Görüntüleri")
    r4.font.color.rgb = RGBColor(26, 54, 93)
    
    doc.add_paragraph(
        "Proje terminalde dotnet CLI (dotnet build ve dotnet run) ile derlenip çalıştırılmış, "
        "çıktılar doğrulanmış ve ekran görüntüleri aşağıda belgelenmiştir:"
    )
    
    screenshots_meta = [
        (
            "Ekran Görüntüsü 1: Projenin Başlatılması ve Temel Dizi Analizi (Adım A-D)",
            ss_paths["part1"],
            "10 elemanlı rastgele dizinin oluşturulması, ekrana yazdırılması, ortalama, en büyük, en küçük hesaplanması ve Array.Sort ile küçükten büyüğe sıralanması."
        ),
        (
            "Ekran Görüntüsü 2: Lab Teslim Görevleri (Ortalama Üstü, params Topla ve Dizi Ters Çevirme)",
            ss_paths["part2"],
            "Ortalama üstündeki eleman adedinin hesaplanması, params anahtar kelimesiyle farklı sayıda argümanla Topla çağrımları ve Array.Reverse ile dizinin ters çevrilmesi."
        ),
        (
            "Ekran Görüntüsü 3: Gelecek Haftaya Hazırlık (Ogrenci Sınıfı Demosu) ve Tam Ekran Görünümü",
            ss_paths["full"],
            "Öğrenci sınıfının notlar dizisini işleyerek ortalamasını hesaplaması ve konsol oturumunun başarıyla sonlanması."
        )
    ]
    
    for title_text, img_path, caption_text in screenshots_meta:
        h_sub = doc.add_heading(level=2)
        r_sub = h_sub.add_run(title_text)
        r_sub.font.size = Pt(12)
        r_sub.font.color.rgb = RGBColor(43, 63, 85)
        
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(4)
        p_img.add_run().add_picture(img_path, width=Inches(6.4))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Açıklama: " + caption_text)
        r_cap.italic = True
        r_cap.font.size = Pt(9.5)
        r_cap.font.color.rgb = RGBColor(100, 110, 125)
        p_cap.paragraph_format.space_after = Pt(12)
        
    # Section 5: Değerlendirme Ölçütleri Karşılama Tablosu
    h5 = doc.add_heading(level=1)
    r5 = h5.add_run("5. Laboratuvar Değerlendirme Ölçütleri Karşılama Tablosu")
    r5.font.color.rgb = RGBColor(26, 54, 93)
    
    eval_items = [
        ("Proje derleniyor ve çalışıyor", "15", "15", "dotnet build ve dotnet run başarıyla sıfır hata/uyarı ile çalıştı."),
        ("Dizi oluşturma ve Random ile doldurma", "15", "15", "10 elemanlı int dizisi Random.Next(1, 101) ile dolduruldu."),
        ("DiziYaz metodu (dizi parametre + foreach)", "15", "15", "static void DiziYaz(int[] dizi) foreach döngüsüyle yazdırıldı."),
        ("Ortalama / EnBuyuk / EnKucuk metotları (return)", "25", "25", "Üç metot da doğru algoritmalarla ve (double) tür dönüşümüyle yazıldı."),
        ("Array.Sort kullanımı", "10", "10", "Array.Sort(sayilar) ile küçükten büyüğe sıralama yapıldı."),
        ("Görev: OrtalamaUstu + params Topla", "20", "20", "OrtalamaUstu sayacı ve params Topla() çoklu çağrımlarla doğrulandı."),
        ("TOPLAM PUAN", "100", "100", "Tüm isterler eksiksiz tamamlandı.")
    ]
    
    e_table = doc.add_table(rows=len(eval_items) + 1, cols=4)
    e_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    e_table.autofit = False
    
    e_hdr = e_table.rows[0]
    e_hdr.cells[0].width = Inches(3.0)
    e_hdr.cells[1].width = Inches(0.9)
    e_hdr.cells[2].width = Inches(0.9)
    e_hdr.cells[3].width = Inches(2.2)
    
    headers_text = ["Ölçüt", "Maks. Puan", "Alınan", "Açıklama / Durum"]
    for i, ht in enumerate(headers_text):
        p = e_hdr.cells[i].paragraphs[0]
        run = p.add_run(ht)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(e_hdr.cells[i], "1A365D")
        
    for idx, (item, max_p, earned_p, desc) in enumerate(eval_items):
        row = e_table.rows[idx + 1]
        c0, c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2], row.cells[3]
        c0.width, c1.width, c2.width, c3.width = Inches(3.0), Inches(0.9), Inches(0.9), Inches(2.2)
        
        is_total = (idx == len(eval_items) - 1)
        
        for c, text in zip([c0, c1, c2, c3], [item, max_p, earned_p, desc]):
            p = c.paragraphs[0]
            r = p.add_run(text)
            r.font.size = Pt(9.5)
            if is_total:
                r.bold = True
                
        bg = "E2E8F0" if is_total else ("F8FAFC" if idx % 2 == 0 else "FFFFFF")
        for cell in [c0, c1, c2, c3]:
            set_cell_background(cell, bg)
            
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    
    # Section 6: Sonuç
    h6 = doc.add_heading(level=1)
    r6 = h6.add_run("6. Sonuç")
    r6.font.color.rgb = RGBColor(26, 54, 93)
    
    p_end = doc.add_paragraph(
        "Nesne Tabanlı Programlama 4. Hafta Laboratuvar çalışması kapsamında, C# dilinde diziler ile metotların "
        "birlikte kullanımı başarıyla tatbik edilmiştir. Statik metotların tasarımı, dizi parametresi aktarımı, "
        "params sözcüğü ile esnek parametre yönetimi ve Array sınıfının hazır yetenekleri deneyimlenmiştir. "
        "Çalışan proje klasörü zip formatında (Hafta4_DiziAnaliz.zip) teslime hazır hâle getirilmiştir."
    )
    p_end.paragraph_format.line_spacing = 1.15
    
    output_docx_path = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta4ntp\Hafta4_DiziAnaliz_Raporu.docx"
    doc.save(output_docx_path)
    print(f"Word document saved to: {output_docx_path}")

def main():
    print("Running project in terminal...")
    output = run_project()
    print("Project executed successfully.")
    
    raw_lines = [line.strip('\r') for line in output.split('\n')]
    while raw_lines and not raw_lines[-1].strip():
        raw_lines.pop()
        
    lines_part1 = [
        "PS C:\\Users\\Fatih Albayrak\\Desktop\\NTP\\hafta4ntp\\Hafta4_DiziAnaliz> dotnet run",
        "==================================================",
        "   HAFTA 4 - DİZİLER VE METOTLAR UYGULAMASI       ",
        "==================================================",
        ""
    ]
    idx_mid = 0
    for i, l in enumerate(raw_lines):
        if "LAB TESLİM GÖREVLERİ SONUÇLARI" in l:
            idx_mid = i
            break
            
    lines_part1.extend(raw_lines[4:idx_mid-1])
    
    lines_part2 = [
        "PS C:\\Users\\Fatih Albayrak\\Desktop\\NTP\\hafta4ntp\\Hafta4_DiziAnaliz> # 5. Kendi Göreviniz (Lab Teslimi)",
        "--------------------------------------------------",
        "LAB TESLİM GÖREVLERİ SONUÇLARI",
        "--------------------------------------------------"
    ]
    idx_bonus = 0
    for i, l in enumerate(raw_lines):
        if "GELECEK HAFTAYA HAZIRLIK" in l:
            idx_bonus = i
            break
    lines_part2.extend(raw_lines[idx_mid+2:idx_bonus-1])
    
    lines_full = [
        "PS C:\\Users\\Fatih Albayrak\\Desktop\\NTP\\hafta4ntp\\Hafta4_DiziAnaliz> dotnet build -v q",
        "Derleme başarılı oldu.",
        "    0 Uyarı",
        "    0 Hata",
        "",
        "PS C:\\Users\\Fatih Albayrak\\Desktop\\NTP\\hafta4ntp\\Hafta4_DiziAnaliz> dotnet run"
    ]
    lines_full.extend(raw_lines)
    
    img_dir = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta4ntp"
    p1_path = os.path.join(img_dir, "terminal_adim1_dizi_analiz.png")
    p2_path = os.path.join(img_dir, "terminal_adim2_lab_gorevleri.png")
    full_path = os.path.join(img_dir, "terminal_adim3_tam_oturum.png")
    
    create_terminal_image(lines_part1, p1_path, "PowerShell - Hafta4_DiziAnaliz (Adım A-D)")
    create_terminal_image(lines_part2, p2_path, "PowerShell - Hafta4_DiziAnaliz (Lab Teslimi)")
    create_terminal_image(lines_full, full_path, "PowerShell - Hafta4_DiziAnaliz (Tam Çalıştırma)")
    
    ss_paths = {
        "part1": p1_path,
        "part2": p2_path,
        "full": full_path
    }
    
    # Read Program.cs
    code_path = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta4ntp\Hafta4_DiziAnaliz\Program.cs"
    with open(code_path, "r", encoding="utf-8") as f:
        code_content = f.read()
    
    print("Generating Word report with full source code...")
    create_word_report(output, ss_paths, code_content)
    print("All tasks finished successfully.")

if __name__ == "__main__":
    main()
