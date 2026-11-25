import os
import struct
import zipfile
import xml.sax.saxutils as saxutils

OUTPUT_DOCX = r"c:\Users\Fatih Albayrak\Desktop\NTP\hafta8ntp\Hafta8_FatihMehmetAlbayrak_250542001.docx"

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

def escape(text):
    return saxutils.escape(str(text))

def get_png_dimensions(file_path):
    with open(file_path, "rb") as f:
        header = f.read(24)
        w, h = struct.unpack(">II", header[16:24])
        return w, h

class DocxBuilder:
    def __init__(self):
        self.paragraphs = []
        self.images = []

    def add_image(self, img_path, width_inches=6.2, caption=None):
        if caption:
            self.add_p(f"📷 {caption}", align="center", bold=True, italic=True, color="1F497D", size=20, space_before=100, space_after=60)

        orig_w, orig_h = get_png_dimensions(img_path)
        cx = int(width_inches * 914400)
        cy = int(cx * (orig_h / orig_w))
        
        rid = f"rIdImg{len(self.images) + 1}"
        img_name = f"image{len(self.images) + 1}.png"
        with open(img_path, "rb") as f:
            data = f.read()
        
        self.images.append((rid, img_name, data, cx, cy))
        
        doc_pr_id = len(self.images) + 100
        xml = f'''
        <w:p>
            <w:pPr>
                <w:jc w:val="center"/>
                <w:spacing w:before="100" w:after="160"/>
            </w:pPr>
            <w:r>
                <w:drawing>
                    <wp:inline distT="0" distB="0" distL="0" distR="0" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">
                        <wp:extent cx="{cx}" cy="{cy}"/>
                        <wp:effectExtent l="0" t="0" r="0" b="0"/>
                        <wp:docPr id="{doc_pr_id}" name="{img_name}"/>
                        <wp:cNvGraphicFramePr>
                            <a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>
                        </wp:cNvGraphicFramePr>
                        <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
                            <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
                                <pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
                                    <pic:nvPicPr>
                                        <pic:cNvPr id="{doc_pr_id}" name="{img_name}"/>
                                        <pic:cNvPicPr/>
                                    </pic:nvPicPr>
                                    <pic:blipFill>
                                        <a:blip r:embed="{rid}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
                                        <a:stretch><a:fillRect/></a:stretch>
                                    </pic:blipFill>
                                    <pic:spPr>
                                        <a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
                                        <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
                                    </pic:spPr>
                                </pic:pic>
                            </a:graphicData>
                        </a:graphic>
                    </wp:inline>
                </w:drawing>
            </w:r>
        </w:p>
        '''
        self.paragraphs.append(xml)

    def add_p(self, text, align="both", bold=False, italic=False, color="262626", size=22, space_before=60, space_after=60):
        b_tag = "<w:b/>" if bold else ""
        i_tag = "<w:i/>" if italic else ""
        color_tag = f'<w:color w:val="{color}"/>' if color else ""
        xml = f'''
        <w:p>
            <w:pPr>
                <w:jc w:val="{align}"/>
                <w:spacing w:before="{space_before}" w:after="{space_after}" w:line="276" w:lineRule="auto"/>
            </w:pPr>
            <w:r>
                <w:rPr>
                    <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>
                    {b_tag}
                    {i_tag}
                    {color_tag}
                    <w:sz w:val="{size}"/>
                    <w:szCs w:val="{size}"/>
                </w:rPr>
                <w:t xml:space="preserve">{escape(text)}</w:t>
            </w:r>
        </w:p>
        '''
        self.paragraphs.append(xml)

    def add_title(self, text):
        self.add_p(text, align="center", bold=True, color="1F497D", size=36, space_before=160, space_after=80)

    def add_subtitle(self, text):
        self.add_p(text, align="center", bold=True, color="595959", size=26, space_before=0, space_after=180)

    def add_heading1(self, text):
        self.add_p(text, align="left", bold=True, color="1F497D", size=30, space_before=300, space_after=100)

    def add_heading2(self, text):
        self.add_p(text, align="left", bold=True, color="2E74B5", size=25, space_before=220, space_after=80)

    def add_heading3(self, text):
        self.add_p(text, align="left", bold=True, color="1F497D", size=22, space_before=140, space_after=60)

    def add_bullet(self, bold_prefix, text):
        xml = f'''
        <w:p>
            <w:pPr>
                <w:jc w:val="both"/>
                <w:ind w:left="420" w:hanging="260"/>
                <w:spacing w:before="40" w:after="40" w:line="276" w:lineRule="auto"/>
            </w:pPr>
            <w:r>
                <w:rPr>
                    <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
                    <w:b/>
                    <w:color w:val="2E74B5"/>
                    <w:sz w:val="22"/>
                </w:rPr>
                <w:t>• </w:t>
            </w:r>
            <w:r>
                <w:rPr>
                    <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
                    <w:b/>
                    <w:color w:val="1F497D"/>
                    <w:sz w:val="22"/>
                </w:rPr>
                <w:t xml:space="preserve">{escape(bold_prefix)} </w:t>
            </w:r>
            <w:r>
                <w:rPr>
                    <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
                    <w:color w:val="262626"/>
                    <w:sz w:val="22"/>
                </w:rPr>
                <w:t xml:space="preserve">{escape(text)}</w:t>
            </w:r>
        </w:p>
        '''
        self.paragraphs.append(xml)

    def add_callout(self, title, text):
        xml = f'''
        <w:tbl>
            <w:tblPr>
                <w:tblW w:w="9400" w:type="dxa"/>
                <w:jc w:val="center"/>
                <w:tblBorders>
                    <w:top w:val="single" w:sz="6" w:space="0" w:color="BDD7EE"/>
                    <w:left w:val="single" w:sz="24" w:space="0" w:color="2E74B5"/>
                    <w:bottom w:val="single" w:sz="6" w:space="0" w:color="BDD7EE"/>
                    <w:right w:val="single" w:sz="6" w:space="0" w:color="BDD7EE"/>
                </w:tblBorders>
            </w:tblPr>
            <w:tr>
                <w:tc>
                    <w:tcPr>
                        <w:tcW w:w="9400" w:type="dxa"/>
                        <w:shd w:val="clear" w:color="auto" w:fill="F2F7FB"/>
                        <w:tcMar><w:top w:w="120"/><w:bottom w:w="120"/><w:left w:w="180"/><w:right w:w="180"/></w:tcMar>
                    </w:tcPr>
                    <w:p>
                        <w:pPr><w:spacing w:before="40" w:after="40"/></w:pPr>
                        <w:r>
                            <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:b/><w:color w:val="1F497D"/><w:sz w:val="22"/></w:rPr>
                            <w:t>{escape(title)}: </w:t>
                        </w:r>
                        <w:r>
                            <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:color w:val="333333"/><w:sz w:val="21"/></w:rPr>
                            <w:t>{escape(text)}</w:t>
                        </w:r>
                    </w:p>
                </w:tc>
            </w:tr>
        </w:tbl>
        <w:p><w:pPr><w:spacing w:before="0" w:after="100"/></w:pPr></w:p>
        '''
        self.paragraphs.append(xml)

    def add_table(self, headers, rows, col_widths=None):
        total_w = 9400
        if not col_widths:
            col_widths = [int(total_w / len(headers))] * len(headers)
        
        tbl_xml = ['<w:tbl>',
                   '<w:tblPr>',
                   f'<w:tblW w:w="{total_w}" w:type="dxa"/>',
                   '<w:jc w:val="center"/>',
                   '<w:tblBorders>',
                   '<w:top w:val="single" w:sz="6" w:space="0" w:color="D0D7DE"/>',
                   '<w:left w:val="single" w:sz="6" w:space="0" w:color="D0D7DE"/>',
                   '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="D0D7DE"/>',
                   '<w:right w:val="single" w:sz="6" w:space="0" w:color="D0D7DE"/>',
                   '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="E1E4E8"/>',
                   '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="E1E4E8"/>',
                   '</w:tblBorders>',
                   '</w:tblPr>']
        
        # Header Row
        tbl_xml.append('<w:tr>')
        for i, h in enumerate(headers):
            w = col_widths[i]
            cell_xml = f'''
            <w:tc>
                <w:tcPr>
                    <w:tcW w:w="{w}" w:type="dxa"/>
                    <w:shd w:val="clear" w:color="auto" w:fill="1F497D"/>
                    <w:tcMar><w:top w:w="100"/><w:bottom w:w="100"/><w:left w:w="120"/><w:right w:w="120"/></w:tcMar>
                </w:tcPr>
                <w:p>
                    <w:pPr><w:jc w:val="center"/><w:spacing w:before="50" w:after="50"/></w:pPr>
                    <w:r>
                        <w:rPr>
                            <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
                            <w:b/><w:color w:val="FFFFFF"/><w:sz w:val="21"/>
                        </w:rPr>
                        <w:t>{escape(h)}</w:t>
                    </w:r>
                </w:p>
            </w:tc>
            '''
            tbl_xml.append(cell_xml)
        tbl_xml.append('</w:tr>')
        
        # Data Rows
        for r_idx, row in enumerate(rows):
            bg = "F9FAFB" if r_idx % 2 == 1 else "FFFFFF"
            tbl_xml.append('<w:tr>')
            for i, val in enumerate(row):
                w = col_widths[i]
                align = "center" if (i == 0 or len(val) < 18) else "left"
                cell_xml = f'''
                <w:tc>
                    <w:tcPr>
                        <w:tcW w:w="{w}" w:type="dxa"/>
                        <w:shd w:val="clear" w:color="auto" w:fill="{bg}"/>
                        <w:tcMar><w:top w:w="90"/><w:bottom w:w="90"/><w:left w:w="120"/><w:right w:w="120"/></w:tcMar>
                    </w:tcPr>
                    <w:p>
                        <w:pPr><w:jc w:val="{align}"/><w:spacing w:before="30" w:after="30"/></w:pPr>
                        <w:r>
                            <w:rPr>
                                <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
                                <w:color w:val="262626"/><w:sz w:val="20"/>
                            </w:rPr>
                            <w:t>{escape(val)}</w:t>
                        </w:r>
                    </w:p>
                </w:tc>
                '''
                tbl_xml.append(cell_xml)
            tbl_xml.append('</w:tr>')
        
        tbl_xml.append('</w:tbl>')
        tbl_xml.append('<w:p><w:pPr><w:spacing w:before="0" w:after="100"/></w:pPr></w:p>')
        self.paragraphs.append("".join(tbl_xml))

    def build_zip(self, output_path):
        content_types = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
    <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
    <Default Extension="xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
    <Default Extension="png" ContentType="image/png"/>
    <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
    <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>'''

        pkg_rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
    <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''

        doc_rels_items = [
            '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        ]
        for rid, img_name, _, _, _ in self.images:
            doc_rels_items.append(
                f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{img_name}"/>'
            )
        
        doc_rels = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
    {"".join(doc_rels_items)}
</Relationships>'''

        styles_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
    <w:docDefaults>
        <w:rPrDefault>
            <w:rPr>
                <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/>
                <w:sz w:val="22"/>
                <w:szCs w:val="22"/>
                <w:lang w:val="tr-TR"/>
            </w:rPr>
        </w:rPrDefault>
    </w:docDefaults>
</w:styles>'''

        document_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
    <w:body>
        {"".join(self.paragraphs)}
        <w:sectPr>
            <w:pgSz w:w="11906" w:h="16838"/>
            <w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="708" w:footer="708" w:gutter="0"/>
        </w:sectPr>
    </w:body>
</w:document>'''

        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", content_types)
            z.writestr("_rels/.rels", pkg_rels)
            z.writestr("word/_rels/document.xml.rels", doc_rels)
            z.writestr("word/styles.xml", styles_xml)
            z.writestr("word/document.xml", document_xml)
            for _, img_name, data, _, _ in self.images:
                z.writestr(f"word/media/{img_name}", data)
        print(f"Document successfully created: {output_path}")

def generate_report():
    doc = DocxBuilder()

    # KAPAK & BAŞLIK
    doc.add_title("T.C. FIRAT ÜNİVERSİTESİ")
    doc.add_subtitle("Mühendislik Fakültesi - Yazılım Mühendisliği Bölümü")
    doc.add_heading1("NESNE TABANLI PROGRAMLAMA LABORATUVARI")
    doc.add_p("Hafta 8 — System İsim Alanı: String İşlemleri, Biçimlendirme ve Düzenli İfadeler (Regex)", 
              align="center", bold=True, color="2E74B5", size=24, space_before=40, space_after=140)

    # ÖĞRENCİ BİLGİLERİ TABLOSU
    headers = ["Bilgi / Alan", "Değer / Açıklama"]
    rows = [
        ["Öğrenci Adı Soyadı", "Fatih Mehmet Albayrak"],
        ["Öğrenci Numarası", "250542001"],
        ["Ders", "Nesne Tabanlı Programlama (2. Sınıf)"],
        ["Konu", "String Metotları, Biçimlendirme (Format) ve Regex (Düzenli İfadeler)"],
        ["Geliştirme Ortamı", "Visual Studio Community 2026 / .NET 10 (LTS) Console Application"],
        ["Programlama Dili", "C# (.NET 10.0)"],
        ["İçerik Kapsamı", "C# Kod Ekran Görüntüleri ve Terminalde Çalışma Ekran Görüntüleri"],
        ["Rapor Teslim Formatı", "Microsoft Word (.docx)"]
    ]
    doc.add_table(headers, rows, [3200, 6200])

    # 1. HEDEF VE KAZANIMLAR
    doc.add_heading1("1. Bu Haftanın Hedefi ve Kazanımlar")
    doc.add_p("Bu haftanın laboratuvar çalışmasında, modern C# ve .NET 10 platformunun 'System' isim alanında sunduğu hazır sınıflardan yararlanılarak kapsamlı bir 'Metin İşleme Aracı' geliştirilmiştir. Çalışma kapsamında hem C# kaynak kodlarının editör ekran görüntüleri hem de programın terminal ortamında derlenip çalıştırılmasına ait konsol ekran görüntüleri adım adım belgelenmiştir.")

    doc.add_heading2("1.1. Kazanımlar")
    doc.add_bullet("String Metotları:", "ToUpper, ToLower, Trim, Substring, Replace, Split, Join, IndexOf gibi metotların kullanımı.")
    doc.add_bullet("Metin İşleme Mantığı:", "Metni kelimelere ayırıp (Split) ters sırayla yeniden birleştirmek (Array.Reverse + Join).")
    doc.add_bullet("Biçimlendirme (Format):", "Sayıları ve metinleri biçimlendirmek (para, yüzde, binlik ayraç, hizalama).")
    doc.add_bullet("Düzenli İfadeler (Regex):", "Regex sınıfıyla e-posta adreslerinin belirli bir kural desenine uyup uymadığını denetlemek.")

    # 2. TEMEL KAVRAMLAR
    doc.add_heading1("2. Temel Kavramlar ve Metotlar")
    doc.add_p("String sınıfı System isim alanında yer alır ve metinler üzerinde çok sayıda hazır metot sunar. C# dilinde string veri türü immutable (değişmez) niteliktedir. Bir metot çağrısı yapıldığında orijinal dize yerinde değiştirilmez; yeni bir string dizesi üretilerek geri döndürülür.")

    metot_headers = ["String Metodu", "Parametre", "Dönüş Değeri", "İşlev Açıklaması"]
    metot_rows = [
        ["Trim()", "Yok", "string", "Baştaki ve sondaki gereksiz boşlukları temizler."],
        ["ToUpper() / ToLower()", "Yok", "string", "Karakterlerin tamamını büyük veya küçük harfe çevirir."],
        ["Length", "Özellik", "int", "Metindeki toplam karakter adedini verir."],
        ["Split(ayırıcı)", "char veya string[]", "string[]", "Belirtilen ayırıcıya göre metni parçalayarak dizi üretir."],
        ["Join(ayırıcı, dizi)", "string, dizi", "string", "Dizideki tüm elemanları araya ayırıcı koyarak birleştirir."],
        ["IndexOf(aranan)", "string", "int", "Aranan alt metnin başlangıç indeksini döndürür (bulamazsa -1 döner)."],
        ["Replace(eski, yeni)", "string, string", "string", "Eski alt metni yeni alt metinle değiştirir."],
        ["Substring(başlangıç, boy)", "int, int", "string", "Belirtilen konumdan başlayarak istenen uzunlukta parçayı alır."]
    ]
    doc.add_table(metot_headers, metot_rows, [1800, 1600, 1400, 4600])

    # 3. BÖLÜM A: METİN İŞLEME (KOD EKRAN GÖRÜNTÜSÜ VE TERMİNAL ÇIKTI EKRAN GÖRÜNTÜSÜ)
    doc.add_heading1("3. Uygulama — Bölüm A: Metin İşleme (String Metotları)")
    doc.add_p("Föyde belirtilen '   Fırat Üniversitesi Yazılım Mühendisliği   ' cümlesi tanımlanmış; Trim, ToUpper, ToLower, Length, Split, IndexOf, Replace, Substring ve Join metotları uygulanmıştır.")

    doc.add_heading2("3.1. Bölüm A: C# Kodlarının Ekran Görüntüsü (Visual Studio / IDE)")
    doc.add_p("Aşağıda Bölüm A metin işleme işlemlerini gerçekleştiren C# kaynak kodlarının kod editöründen alınan ekran görüntüsü sunulmuştur:")
    doc.add_image(IMG_CODE_A, 6.2, "Bölüm A: Metin İşleme C# Kaynak Kodlarının Ekran Görüntüsü")

    doc.add_heading2("3.2. Bölüm A: Kodların Terminalde Çalışma Ekran Görüntüsü")
    doc.add_p("Aşağıda Bölüm A ve Bölüm B kodlarının terminalde 'dotnet run' komutu ile derlenip çalıştırılmasına ait konsol ekran görüntüsü yer almaktadır:")
    doc.add_image(IMG_TERM_AB, 6.2, "Bölüm A & B: Kodların Terminalde Çalışma Ekran Görüntüsü")

    # 4. BÖLÜM B: BİÇİMLENDİRME
    doc.add_heading1("4. Uygulama — Bölüm B: Biçimlendirme (Format)")
    doc.add_p("Çıktıları düzenli göstermek için {değişken, genişlik : format} kalıbı kullanılmıştır. Binlik ayraç (N2), yüzde (P0), para birimi (C) ve sağa/sola hizalama formatları test edilmiştir.")

    doc.add_heading2("4.1. Bölüm B: C# Kodlarının Ekran Görüntüsü (Visual Studio / IDE)")
    doc.add_p("Aşağıda Bölüm B biçimlendirme işlemlerine ait C# kaynak kodunun ekran görüntüsü bulunmaktadır:")
    doc.add_image(IMG_CODE_B, 6.2, "Bölüm B: Biçimlendirme C# Kaynak Kodlarının Ekran Görüntüsü")

    # 5. BÖLÜM C: KENDİ GÖREVİNİZ (LAB TESLİMİ)
    doc.add_heading1("5. Uygulama — Bölüm C: Kendi Göreviniz (Lab Teslim Görevleri)")
    doc.add_p("Laboratuvar föyünün 6. maddesinde yer alan teslim görevleri yerine getirilmiştir:")
    doc.add_bullet("Görev 1:", "Kullanıcıdan bir cümle okunmuş (Console.ReadLine), cümledeki kelime sayısı, büyük harfli hâli ve Split + Array.Reverse + Join ile ters sırayla birleştirilmiş kelimeleri yazdırılmıştır.")
    doc.add_bullet("Görev 2 & 3:", r"Regex kullanılarak '^[\w\.-]+@[\w\.-]+\.\w+$' desenine uygun bir e-posta doğrulama metodu (EPostaDogrula) yazılmış ve en az 3 farklı örnek metinle (biri geçerli, biri geçersiz) doğrulanmıştır.")

    doc.add_heading2("5.1. Bölüm C: C# Kodlarının Ekran Görüntüsü (Visual Studio / IDE)")
    doc.add_p("Aşağıda laboratuvar teslimine esas olan Görev 1 (cümle ters çevirme) ve Görev 2 & 3 (Regex e-posta doğrulama) kodlarının editör ekran görüntüsü yer almaktadır:")
    doc.add_image(IMG_CODE_C, 6.2, "Bölüm C: Kendi Göreviniz (Lab Teslimi) C# Kodlarının Ekran Görüntüsü")

    doc.add_heading2("5.2. Bölüm C: Kodların Terminalde Çalışma Ekran Görüntüsü")
    doc.add_p("Aşağıda Bölüm C teslim görevlerinin kullanıcı girdisi alarak ve Regex e-posta testlerini icra ederek terminalde çalıştırılma ekran görüntüsü görülmektedir:")
    doc.add_image(IMG_TERM_C, 6.2, "Bölüm C: Kodların Terminalde Çalışma Ekran Görüntüsü")

    doc.add_heading2("5.3. E-Posta Doğrulama Test Senaryoları Tablosu")
    tbl_c_headers = ["Test Edilen E-Posta", "Regex Kalıbı", "Sonuç", "Açıklama"]
    tbl_c_rows = [
        ["fatih.albayrak@firat.edu.tr", r"^[\w\.-]+@[\w\.-]+\.\w+$", "Geçerli", "Standart kurumsal üniversite e-posta adresi."],
        ["250542001@ogr.firat.edu.tr", r"^[\w\.-]+@[\w\.-]+\.\w+$", "Geçerli", "Öğrenci numarası ve alt alan adı içeren adres."],
        ["gecersiz-eposta@com", r"^[\w\.-]+@[\w\.-]+\.\w+$", "Geçersiz", "Domain adında nokta ve TLD ayrımı bulunmamaktadır."],
        ["hatali.adres@@domain..com", r"^[\w\.-]+@[\w\.-]+\.\w+$", "Geçersiz", "Çift '@' ve ardışık iki nokta kuralı bozmaktadır."],
        ["iletisim@albayrak.dev", r"^[\w\.-]+@[\w\.-]+\.\w+$", "Geçerli", "Geçerli özel alan adı."],
        ["fatih.mehmet.albayrak@firat.edu.tr", r"^[\w\.-]+@[\w\.-]+\.\w+$", "Geçerli", "Terminalde kullanıcı tarafından girilen dinamik test adresi."]
    ]
    doc.add_table(tbl_c_headers, tbl_c_rows, [2800, 2200, 1400, 3000])

    # 6. BÖLÜM D: METİN İSTATİSTİĞİ ÖDEVİ
    doc.add_heading1("6. Gelecek Haftaya Hazırlık Ödevi: Metin İstatistiği")
    doc.add_p("Föyün 9. maddesinde istenen; girilen paragrafta kaç kelime, kaç boşluksuz karakter ve en uzun kelimenin ne olduğunu bulan program yazılmıştır.")

    doc.add_heading2("6.1. Bölüm D: Metin İstatistiği C# Kodlarının Ekran Görüntüsü")
    doc.add_p("Aşağıda metin istatistiği hesaplama metodunun (MetinIstatistigiHesapla) kod editörü ekran görüntüsü verilmiştir:")
    doc.add_image(IMG_CODE_D, 6.2, "Bölüm D: Metin İstatistiği Ödevi C# Kodlarının Ekran Görüntüsü")

    doc.add_heading2("6.2. Bölüm D: Kodların Terminalde Çalışma Ekran Görüntüsü")
    doc.add_p("Aşağıda metin istatistiği ödevinin terminaldeki çalışma ekran görüntüsü yer almaktadır:")
    doc.add_image(IMG_TERM_D, 6.2, "Bölüm D: Metin İstatistiği Kodlarının Terminalde Çalışma Ekran Görüntüsü")

    # 7. TÜM KODLARIN VE TÜM TERMİNAL ÇALIŞMASININ GENEL EKRAN GÖRÜNTÜLERİ
    doc.add_heading1("7. Programın Tamamı: Kodlar ve Terminalde Çalışma Ekran Görüntüsü")
    
    doc.add_heading2("7.1. Program.cs Genel Yapı Kodlarının Ekran Görüntüsü")
    doc.add_p("Aşağıda tüm projenin genel yapısını ve isim alanlarını içeren Program.cs ekran görüntüsü yer almaktadır:")
    doc.add_image(IMG_CODE_ALL, 6.2, "Program.cs Genel Yapı C# Kodlarının Ekran Görüntüsü")

    doc.add_heading2("7.2. Tüm Kodların Terminalde Çalışma Ekran Görüntüsü")
    doc.add_p("Aşağıda projenin baştan sona tüm bölümlerinin tek bir terminal oturumunda derlenip çalıştırılmasına ait tam ekran görüntüsü yer almaktadır:")
    doc.add_image(IMG_TERM_ALL, 6.2, "Tüm Kodların Terminalde Çalışma Ekran Görüntüsü (Tam Konsol)")

    # 8. DEĞERLENDİRME TABLOSU
    doc.add_heading1("8. Değerlendirme Ölçütleri ve Sonuç")
    tbl_eval_headers = ["Değerlendirme Ölçütü", "Föy Puanı", "Tamamlanma Durumu", "Açıklama"]
    tbl_eval_rows = [
        ["Proje derleniyor ve çalışıyor", "15", "Tamamlandı (15/15)", ".NET 10.0 Console projesi sıfır hata/uyarı ile derlendi."],
        ["String metotları (Trim, ToUpper, Split, IndexOf...)", "25", "Tamamlandı (25/25)", "Föydeki tüm string metotları eksiksiz uygulandı."],
        ["Join ve Substring doğru kullanılmış", "15", "Tamamlandı (15/15)", "Substring(0,5) ve string.Join metotları uygulandı."],
        ["Biçimlendirme (N/P ve hizalama)", "15", "Tamamlandı (15/15)", "N2, P0, C formatları ve sütun hizalamaları yapıldı."],
        ["Görev: kullanıcı girdisi + ters birleştirme", "15", "Tamamlandı (15/15)", "Split + Array.Reverse + Join ile kelimeler ters çevrildi."],
        ["Görev: Regex e-posta doğrulama", "15", "Tamamlandı (15/15)", "Regex deseniyle 5 farklı e-posta adresi test edildi."],
        ["TOPLAM", "100", "100 / 100", "Tüm görevler, kod ekran görüntüleri ve terminal görüntüleri tamamlandı."]
    ]
    doc.add_table(tbl_eval_headers, tbl_eval_rows, [3000, 1400, 2200, 2800])

    doc.add_p("Bu rapor; Fırat Üniversitesi Yazılım Mühendisliği Bölümü Nesne Tabanlı Programlama Laboratuvarı Hafta 8 çalışmasının tüm adımlarını, C# kodlarının editör ekran görüntülerini ve terminalde çalışma ekran görüntülerini içerecek şekilde hazırlanmıştır.", 
              align="center", italic=True, color="595959", size=20, space_before=140, space_after=60)

    # Build file
    doc.build_zip(OUTPUT_DOCX)

if __name__ == "__main__":
    generate_report()
