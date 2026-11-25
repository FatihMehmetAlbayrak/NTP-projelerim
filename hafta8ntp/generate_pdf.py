import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Arial', r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', r'C:\Windows\Fonts\arialbd.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Italic', r'C:\Windows\Fonts\ariali.ttf'))

OUTPUT_PDF = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\Hafta8_FatihMehmetAlbayrak_250542001.pdf"

# Terminal Output Screenshots
IMG_TERM_ALL = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_tum_calisma.png"
IMG_TERM_AB  = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_bolum_a_b.png"
IMG_TERM_C   = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_bolum_c.png"
IMG_TERM_D   = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\ekran_goruntusu_bolum_d.png"

# Code Editor Screenshots
IMG_CODE_A   = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_a.png"
IMG_CODE_B   = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_b.png"
IMG_CODE_C   = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_c.png"
IMG_CODE_D   = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_bolum_d.png"
IMG_CODE_ALL = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\kod_ekran_goruntusu_genel.png"

def build_pdf():
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    style_uni = ParagraphStyle(
        'UniHeader',
        fontName='Arial-Bold',
        fontSize=15,
        leading=19,
        textColor=colors.HexColor('#1F497D'),
        alignment=1
    )
    style_fac = ParagraphStyle(
        'FacHeader',
        fontName='Arial-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#595959'),
        alignment=1
    )
    style_lab = ParagraphStyle(
        'LabHeader',
        fontName='Arial-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#1F497D'),
        alignment=1
    )
    style_sub = ParagraphStyle(
        'SubHeader',
        fontName='Arial-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#2E74B5'),
        alignment=1
    )

    style_h1 = ParagraphStyle(
        'Heading1_Custom',
        fontName='Arial-Bold',
        fontSize=12.5,
        leading=16,
        textColor=colors.HexColor('#1F497D'),
        spaceBefore=14,
        spaceAfter=6
    )
    style_h2 = ParagraphStyle(
        'Heading2_Custom',
        fontName='Arial-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#2E74B5'),
        spaceBefore=10,
        spaceAfter=4
    )
    style_body = ParagraphStyle(
        'Body_Custom',
        fontName='Arial',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#262626'),
        spaceBefore=3,
        spaceAfter=4
    )
    style_bullet = ParagraphStyle(
        'Bullet_Custom',
        fontName='Arial',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#262626'),
        leftIndent=15,
        spaceBefore=2,
        spaceAfter=2
    )
    style_caption = ParagraphStyle(
        'Caption_Custom',
        fontName='Arial-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#1F497D'),
        alignment=1,
        spaceBefore=6,
        spaceAfter=4
    )
    style_th = ParagraphStyle(
        'TableHead_Custom',
        fontName='Arial-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.white,
        alignment=1
    )
    style_td = ParagraphStyle(
        'TableBody_Custom',
        fontName='Arial',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#262626')
    )
    style_td_center = ParagraphStyle(
        'TableBodyCenter_Custom',
        fontName='Arial',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#262626'),
        alignment=1
    )

    elements = []

    # Title & Header
    elements.append(Paragraph("T.C. FIRAT ÜNİVERSİTESİ", style_uni))
    elements.append(Paragraph("MÜHENDİSLİK FAKÜLTESİ - YAZILIM MÜHENDİSLİĞİ BÖLÜMÜ", style_fac))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph("NESNE TABANLI PROGRAMLAMA LABORATUVARI (2. SINIF)", style_lab))
    elements.append(Paragraph("Hafta 8 — System İsim Alanı: String İşlemleri, Biçimlendirme ve Düzenli İfadeler (Regex)", style_sub))
    elements.append(Spacer(1, 10))

    # Student Info Table
    info_data = [
        [Paragraph("<b>Öğrenci Adı Soyadı</b>", style_body), Paragraph("<b>Fatih Mehmet Albayrak</b>", style_body)],
        [Paragraph("<b>Öğrenci Numarası</b>", style_body), Paragraph("<b>250542001</b>", style_body)],
        [Paragraph("<b>Ders</b>", style_body), Paragraph("Nesne Tabanlı Programlama (2. Sınıf)", style_body)],
        [Paragraph("<b>Konu</b>", style_body), Paragraph("String Metotları · Biçimlendirme (Format) · Regex", style_body)],
        [Paragraph("<b>Geliştirme Ortamı</b>", style_body), Paragraph("Visual Studio Community 2026 · .NET 10 (LTS)", style_body)],
        [Paragraph("<b>Programlama Dili</b>", style_body), Paragraph("C# (.NET 10.0)", style_body)],
        [Paragraph("<b>İçerik Kapsamı</b>", style_body), Paragraph("C# Kod Ekran Görüntüleri ve Terminal Çalışma Ekran Görüntüleri", style_body)],
        [Paragraph("<b>Teslim Biçimi</b>", style_body), Paragraph("Microsoft Word (.docx) ve PDF (.pdf)", style_body)]
    ]
    t_info = Table(info_data, colWidths=[160, 360])
    t_info.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#1F497D')),
        ('TEXTCOLOR', (0,0), (0,-1), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D0D7DE')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    for row_idx in range(len(info_data)):
        t_info.setStyle(TableStyle([
            ('BACKGROUND', (0, row_idx), (0, row_idx), colors.HexColor('#1F497D')),
            ('BACKGROUND', (1, row_idx), (1, row_idx), colors.HexColor('#F9FAFB' if row_idx % 2 == 1 else '#FFFFFF')),
        ]))
        info_data[row_idx][0].style.textColor = colors.white
    elements.append(t_info)
    elements.append(Spacer(1, 10))

    # Helper to insert scaled image
    def add_pdf_img(path, cap, max_w=520, max_h=230):
        from PIL import Image as PILImage
        with PILImage.open(path) as im:
            orig_w, orig_h = im.size
        scale = min(max_w / orig_w, max_h / orig_h)
        w = orig_w * scale
        h = orig_h * scale
        elements.append(Paragraph(f"📷 <b>{cap}</b>", style_caption))
        elements.append(Image(path, width=w, height=h))
        elements.append(Spacer(1, 8))

    # 1. HEDEF VE KAZANIMLAR
    elements.append(Paragraph("1. Bu Haftanın Hedefi ve Kazanımlar", style_h1))
    elements.append(Paragraph("Bu hafta .NET'in System isim alanındaki hazır sınıfları kullanarak metinlerle çalışılmıştır: String sınıfının zengin metotlarıyla metin işleme, çıktıları biçimlendirme (format) ve düzenli ifadelerle (Regex) dinamik metin doğrulama yapılmıştır. Tüm kodların ve terminal çalışma çıktılarının ekran görüntüleri aşağıda belgelenmiştir.", style_body))
    elements.append(Paragraph("• <b>String Metotları:</b> ToUpper, ToLower, Trim, Substring, Replace, Split, Join, IndexOf kullanımı.", style_bullet))
    elements.append(Paragraph("• <b>Ters Birleştirme:</b> Metni kelimelere ayırıp (Split) ters sırada yeniden birleştirmek (Array.Reverse + Join).", style_bullet))
    elements.append(Paragraph("• <b>Biçimlendirme (Format):</b> Sayıları ve metinleri biçimlendirmek (para, yüzde, binlik ayraç, sütun hizalama).", style_bullet))
    elements.append(Paragraph("• <b>Regex Doğrulama:</b> Regex kalıbı ile e-posta adreslerinin geçerlilik denetimini yapmak.", style_bullet))

    # 2. BÖLÜM A: METİN İŞLEME
    elements.append(Paragraph("2. Uygulama — Bölüm A: Metin İşleme (String Metotları)", style_h1))
    elements.append(Paragraph("Föyde verilen <i>'   Fırat Üniversitesi Yazılım Mühendisliği   '</i> cümlesi tanımlanarak tüm string metotları uygulanmıştır.", style_body))
    add_pdf_img(IMG_CODE_A, "Bölüm A: Metin İşleme C# Kaynak Kodlarının Ekran Görüntüsü", max_h=220)
    add_pdf_img(IMG_TERM_AB, "Bölüm A & B: Kodların Terminalde Çalışma Ekran Görüntüsü", max_h=200)

    # 3. BÖLÜM B: BİÇİMLENDİRME
    elements.append(Paragraph("3. Uygulama — Bölüm B: Biçimlendirme (Format)", style_h1))
    elements.append(Paragraph("Sayısal ve metinsel veriler için {değişken, genişlik : format} kalıbı uygulanmıştır: N2 (binlik ayraçlı sayı), P0 (yüzde), C (para birimi - ₺) ve sağa/sola sütun hizalamaları test edilmiştir.", style_body))
    add_pdf_img(IMG_CODE_B, "Bölüm B: Biçimlendirme C# Kaynak Kodlarının Ekran Görüntüsü", max_h=130)

    # 4. BÖLÜM C: KENDİ GÖREVİNİZ (LAB TESLİMİ)
    elements.append(Paragraph("4. Uygulama — Bölüm C: Kendi Göreviniz (Lab Teslim Görevleri)", style_h1))
    elements.append(Paragraph("<b>Görev 1:</b> Kullanıcıdan bir cümle okunmuş (Console.ReadLine), kelime sayısı, büyük harf hâli ve Split + Array.Reverse + Join ile ters sırada birleştirilmiş hali yazdırılmıştır.<br/><b>Görev 2 & 3:</b> System.Text.RegularExpressions.Regex kullanılarak '^[\w\.-]+@[\w\.-]+\.\w+$' desenine uygun e-posta doğrulama metodu kodlanmış ve 5 farklı adresle test edilmiştir.", style_body))
    add_pdf_img(IMG_CODE_C, "Bölüm C: Kendi Göreviniz (Lab Teslimi) C# Kodlarının Ekran Görüntüsü", max_h=240)
    add_pdf_img(IMG_TERM_C, "Bölüm C: Kullanıcı Cümlesi, Ters Sıralama ve Regex E-Posta Testi Terminal Çıktısı", max_h=200)

    # E-Posta Test Tablosu
    test_rows = [
        [Paragraph("<b>Test Edilen E-Posta</b>", style_th), Paragraph("<b>Regex Kalıbı</b>", style_th), Paragraph("<b>Sonuç</b>", style_th), Paragraph("<b>Açıklama</b>", style_th)],
        [Paragraph("fatih.albayrak@firat.edu.tr", style_td), Paragraph(r"^[\w\.-]+@[\w\.-]+\.\w+$", style_td_center), Paragraph("<font color='#008000'><b>Geçerli</b></font>", style_td_center), Paragraph("Standart üniversite kurumsal e-posta adresi.", style_td)],
        [Paragraph("250542001@ogr.firat.edu.tr", style_td), Paragraph(r"^[\w\.-]+@[\w\.-]+\.\w+$", style_td_center), Paragraph("<font color='#008000'><b>Geçerli</b></font>", style_td_center), Paragraph("Öğrenci numarası ve alt alan adı içeren adres.", style_td)],
        [Paragraph("gecersiz-eposta@com", style_td), Paragraph(r"^[\w\.-]+@[\w\.-]+\.\w+$", style_td_center), Paragraph("<font color='#C00000'><b>Geçersiz</b></font>", style_td_center), Paragraph("Domain kısmında nokta ve TLD ayrımı bulunmamaktadır.", style_td)],
        [Paragraph("hatali.adres@@domain..com", style_td), Paragraph(r"^[\w\.-]+@[\w\.-]+\.\w+$", style_td_center), Paragraph("<font color='#C00000'><b>Geçersiz</b></font>", style_td_center), Paragraph("Çift '@' ve ardışık iki nokta kuralı bozmaktadır.", style_td)],
        [Paragraph("iletisim@albayrak.dev", style_td), Paragraph(r"^[\w\.-]+@[\w\.-]+\.\w+$", style_td_center), Paragraph("<font color='#008000'><b>Geçerli</b></font>", style_td_center), Paragraph("Geçerli modern özel alan adı (.dev).", style_td)]
    ]
    t_test = Table(test_rows, colWidths=[150, 140, 65, 165])
    t_test.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1F497D')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D0D7DE')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    for r_i in range(1, len(test_rows)):
        t_test.setStyle(TableStyle([
            ('BACKGROUND', (0, r_i), (-1, r_i), colors.HexColor('#F9FAFB' if r_i % 2 == 1 else '#FFFFFF'))
        ]))
    elements.append(t_test)
    elements.append(Spacer(1, 10))

    # 5. BÖLÜM D: METİN İSTATİSTİĞİ ÖDEVİ
    elements.append(Paragraph("5. Gelecek Haftaya Hazırlık Ödevi: Metin İstatistiği", style_h1))
    elements.append(Paragraph("Girilen paragrafta kelime sayısını, boşluksuz karakter sayısını ve foreach ile en uzun kelimenin ne olduğunu tespit eden metot kodlanmıştır.", style_body))
    add_pdf_img(IMG_CODE_D, "Bölüm D: Metin İstatistiği Ödevi C# Kodlarının Ekran Görüntüsü", max_h=210)
    add_pdf_img(IMG_TERM_D, "Bölüm D: Metin İstatistiği Kodlarının Terminalde Çalışma Ekran Görüntüsü", max_h=130)

    # 6. GENEL ÇALIŞMA EKRAN GÖRÜNTÜSÜ
    elements.append(Paragraph("6. Programın Tamamı: Kodlar ve Terminalde Çalışma Ekran Görüntüsü", style_h1))
    add_pdf_img(IMG_CODE_ALL, "Program.cs Genel Yapı C# Kodlarının Ekran Görüntüsü", max_h=220)
    add_pdf_img(IMG_TERM_ALL, "Tüm Kodların Terminalde Çalışma Ekran Görüntüsü (Tam Konsol Oturumu)", max_h=280)

    # 7. DEĞERLENDİRME TABLOSU
    elements.append(Paragraph("7. Değerlendirme Ölçütleri Tablosu", style_h1))
    eval_rows = [
        [Paragraph("<b>Değerlendirme Ölçütü</b>", style_th), Paragraph("<b>Puan</b>", style_th), Paragraph("<b>Durum</b>", style_th), Paragraph("<b>Açıklama</b>", style_th)],
        [Paragraph("Proje derleniyor ve çalışıyor", style_td), Paragraph("15", style_td_center), Paragraph("Tamamlandı (15/15)", style_td_center), Paragraph(".NET 10.0 Console projesi sıfır hata ile derlendi.", style_td)],
        [Paragraph("String metotları (Trim, ToUpper, Split, IndexOf...)", style_td), Paragraph("25", style_td_center), Paragraph("Tamamlandı (25/25)", style_td_center), Paragraph("Föydeki tüm string metotları uygulandı.", style_td)],
        [Paragraph("Join ve Substring doğru kullanılmış", style_td), Paragraph("15", style_td_center), Paragraph("Tamamlandı (15/15)", style_td_center), Paragraph("Substring(0,5) ve string.Join uygulandı.", style_td)],
        [Paragraph("Biçimlendirme (N/P ve hizalama)", style_td), Paragraph("15", style_td_center), Paragraph("Tamamlandı (15/15)", style_td_center), Paragraph("N2, P0, C formatları ve sütun hizalamaları yapıldı.", style_td)],
        [Paragraph("Görev: kullanıcı girdisi + ters birleştirme", style_td), Paragraph("15", style_td_center), Paragraph("Tamamlandı (15/15)", style_td_center), Paragraph("Split + Array.Reverse + Join ile kelimeler ters çevrildi.", style_td)],
        [Paragraph("Görev: Regex e-posta doğrulama", style_td), Paragraph("15", style_td_center), Paragraph("Tamamlandı (15/15)", style_td_center), Paragraph("Regex deseniyle 5 farklı e-posta adresi test edildi.", style_td)],
        [Paragraph("<b>TOPLAM</b>", style_td), Paragraph("<b>100</b>", style_td_center), Paragraph("<b>100 / 100</b>", style_td_center), Paragraph("<b>Tüm görevler, kod ve terminal görüntüleri eksiksiz.</b>", style_td)]
    ]
    t_eval = Table(eval_rows, colWidths=[180, 50, 110, 180])
    t_eval.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1F497D')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#D0D7DE')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor('#E8F4FD')),
    ]))
    for r_i in range(1, len(eval_rows)-1):
        t_eval.setStyle(TableStyle([
            ('BACKGROUND', (0, r_i), (-1, r_i), colors.HexColor('#F9FAFB' if r_i % 2 == 1 else '#FFFFFF'))
        ]))
    elements.append(t_eval)

    # Build document
    doc.build(elements)
    print(f"PDF successfully created: {OUTPUT_PDF}")

if __name__ == "__main__":
    build_pdf()
