import re
import os
import shutil
import zipfile
import subprocess
from xml.etree import ElementTree as ET
import markdown

PROJECT_DIR = "/home/gabrielp2806/Documentos/TUP/Cuarto Cuatrimestre/TIF/Proyecto"
MD_PATH = os.path.join(PROJECT_DIR, "Plan de Trabajo", "Plan_de_Trabajo_TIF.md")
ASSETS_DIR = os.path.join(PROJECT_DIR, "Plan de Trabajo", "assets")

TMP_HTML = "/tmp/plan_final.html"
TMP_DOCX_RAW = "/tmp/plan_final_raw.docx"
TMP_DOCX_STYLED = "/tmp/plan_final_styled.docx"
TMP_PDF = "/tmp/plan_final_styled.pdf"

# 1. Read markdown
with open(MD_PATH, 'r', encoding='utf-8') as f:
    text = f.read()

# 2. Strip redundant mermaid code fences (the PNG images are already included right above them)
clean_text = re.sub(r'```mermaid\s*[\s\S]*?```', '', text)

# 3. Convert markdown to HTML using python-markdown
body_html = markdown.markdown(clean_text, extensions=['tables', 'fenced_code'])

# 4. Wrap with academic styling (Calibri 11, UTN Navy Blue #003366, A4, elegant callouts)
full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Plan de Trabajo – TIF – UTN FRRe / IPP</title>
<style>
@page {{
    size: A4 portrait;
    margin: 2.5cm 2cm 2cm 2.5cm;
}}
body {{
    font-family: 'Calibri', 'Liberation Sans', sans-serif;
    font-size: 11pt;
    line-height: 1.35;
    color: #1e293b;
    max-width: 900px;
    margin: 0 auto;
    padding: 20px;
}}
h1 {{
    color: #003366;
    font-size: 18pt;
    font-weight: bold;
    border-bottom: 2.5px solid #003366;
    padding-bottom: 6px;
    margin-top: 25px;
    margin-bottom: 15px;
    text-align: center;
    page-break-after: avoid;
}}
h2 {{
    color: #003366;
    font-size: 13pt;
    font-weight: bold;
    border-bottom: 1.5px solid #cbd5e1;
    padding-bottom: 4px;
    margin-top: 24px;
    margin-bottom: 10px;
    page-break-after: avoid;
}}
h3 {{
    color: #0369a1;
    font-size: 11.5pt;
    font-weight: bold;
    margin-top: 18px;
    margin-bottom: 8px;
    page-break-after: avoid;
}}
h4 {{
    color: #0f172a;
    font-size: 11pt;
    font-weight: bold;
    margin-top: 14px;
    margin-bottom: 6px;
    page-break-after: avoid;
}}
p {{
    text-align: justify;
    margin: 6px 0;
}}
ul, ol {{
    margin: 6px 0;
    padding-left: 22px;
}}
li {{
    margin-bottom: 4px;
    text-align: justify;
}}
table {{
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0;
    font-size: 9.5pt;
    page-break-inside: avoid;
}}
th {{
    background-color: #003366;
    color: #ffffff;
    font-weight: bold;
    padding: 7px 9px;
    border: 1px solid #003366;
    text-align: left;
}}
td {{
    padding: 6px 9px;
    border: 1px solid #cbd5e1;
    vertical-align: top;
}}
tr:nth-child(even) {{
    background-color: #f8fafc;
}}
blockquote {{
    background-color: #f0f7ff;
    border-left: 4px solid #003366;
    padding: 8px 14px;
    margin: 12px 0;
    border-radius: 0 4px 4px 0;
    font-style: normal;
}}
img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    display: block;
    margin: 14px auto;
}}
hr {{
    border: none;
    border-top: 1px solid #cbd5e1;
    margin: 20px 0;
}}
</style>
</head>
<body>

{body_html}

</body>
</html>"""

with open(TMP_HTML, 'w', encoding='utf-8') as f:
    f.write(full_html)

print("HTML generated successfully:", TMP_HTML)

# 5. Convert to DOCX with Pandoc (WITHOUT --toc so NO English "Table of Contents")
subprocess.run([
    "pandoc",
    TMP_HTML,
    "-o", TMP_DOCX_RAW
], cwd=os.path.join(PROJECT_DIR, "Plan de Trabajo"), check=True)

print("Raw DOCX compiled with Pandoc.")

# 6. Post-process OpenXML in DOCX
ext_dir = "/tmp/final_docx_extract"
if os.path.exists(ext_dir):
    shutil.rmtree(ext_dir)

with zipfile.ZipFile(TMP_DOCX_RAW, 'r') as z:
    z.extractall(ext_dir)

doc_xml_path = os.path.join(ext_dir, 'word', 'document.xml')

w_ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
ET.register_namespace('w', w_ns)
ET.register_namespace('r', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
ET.register_namespace('m', 'http://schemas.openxmlformats.org/officeDocument/2006/math')
ET.register_namespace('v', 'urn:schemas-microsoft-com:vml')
ET.register_namespace('wp', 'http://schemas.openxmlformats.org/wordprocessingDrawing')
ET.register_namespace('w10', 'urn:schemas-microsoft-com:office:word')
ET.register_namespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
ET.register_namespace('pic', 'http://schemas.openxmlformats.org/drawingml/2006/picture')

tree = ET.parse(doc_xml_path)
root = tree.getroot()

def qn(tag):
    return f"{{{w_ns}}}{tag}"

# Configure Page Setup (A4 size + UTN Margins) on sectPr
for sect in root.findall(f".//{qn('sectPr')}"):
    # Remove existing pgSz and pgMar
    for child in list(sect):
        if child.tag in [qn('pgSz'), qn('pgMar')]:
            sect.remove(child)
    
    # A4: 210mm x 297mm (11906 x 16838 twips)
    pgSz = ET.SubElement(sect, qn('pgSz'))
    pgSz.set(qn('w'), '11906')
    pgSz.set(qn('h'), '16838')
    pgSz.set(qn('orient'), 'portrait')
    
    # Margins: Top 2.5cm (1417), Left 2.5cm (1417), Bottom 2.0cm (1134), Right 2.0cm (1134)
    pgMar = ET.SubElement(sect, qn('pgMar'))
    pgMar.set(qn('top'), '1417')
    pgMar.set(qn('left'), '1417')
    pgMar.set(qn('bottom'), '1134')
    pgMar.set(qn('right'), '1134')
    pgMar.set(qn('header'), '708')
    pgMar.set(qn('footer'), '708')
    pgMar.set(qn('gutter'), '0')

# Configure Tables (all 15 tables)
tables = root.findall(f".//{qn('tbl')}")
print(f"Enhancing {len(tables)} tables with UTN institutional styling...")

for tbl in tables:
    # 1. Table Properties
    tblPr = tbl.find(qn('tblPr'))
    if tblPr is None:
        tblPr = ET.Element(qn('tblPr'))
        tbl.insert(0, tblPr)
    
    # Table Width 100% (5000 pct)
    tblW = tblPr.find(qn('tblW'))
    if tblW is None:
        tblW = ET.SubElement(tblPr, qn('tblW'))
    tblW.set(qn('w'), '5000')
    tblW.set(qn('type'), 'pct')
    
    # Table Borders
    old_borders = tblPr.find(qn('tblBorders'))
    if old_borders is not None:
        tblPr.remove(old_borders)
    
    borders = ET.Element(qn('tblBorders'))
    for b_name in ['top', 'left', 'bottom', 'right']:
        b = ET.SubElement(borders, qn(b_name))
        b.set(qn('val'), 'single')
        b.set(qn('sz'), '6')
        b.set(qn('space'), '0')
        b.set(qn('color'), 'CBD5E1')
    for b_name in ['insideH', 'insideV']:
        b = ET.SubElement(borders, qn(b_name))
        b.set(qn('val'), 'single')
        b.set(qn('sz'), '4')
        b.set(qn('space'), '0')
        b.set(qn('color'), 'E2E8F0')
    tblPr.append(borders)
    
    # Cell Margins (padding: top/bottom 6pt=120twips, left/right 8pt=160twips)
    old_cellmar = tblPr.find(qn('tblCellMar'))
    if old_cellmar is not None:
        tblPr.remove(old_cellmar)
    cellmar = ET.Element(qn('tblCellMar'))
    for m_name, val in [('top', '120'), ('bottom', '120'), ('left', '160'), ('right', '160')]:
        m = ET.SubElement(cellmar, qn(m_name))
        m.set(qn('w'), val)
        m.set(qn('type'), 'dxa')
    tblPr.append(cellmar)

    # 2. Rows
    rows = tbl.findall(qn('tr'))
    for r_idx, row in enumerate(rows):
        is_header = (r_idx == 0)
        
        # Row Properties (trPr)
        trPr = row.find(qn('trPr'))
        if trPr is None:
            trPr = ET.Element(qn('trPr'))
            row.insert(0, trPr)
        
        # Prevent row split across pages
        if trPr.find(qn('cantSplit')) is None:
            ET.SubElement(trPr, qn('cantSplit'))
        
        if is_header:
            # Repeat header row on every page
            if trPr.find(qn('tblHeader')) is None:
                ET.SubElement(trPr, qn('tblHeader'))
        
        cells = row.findall(qn('tc'))
        for cell in cells:
            tcPr = cell.find(qn('tcPr'))
            if tcPr is None:
                tcPr = ET.Element(qn('tcPr'))
                cell.insert(0, tcPr)
            
            # Shading
            old_shd = tcPr.find(qn('shd'))
            if old_shd is not None:
                tcPr.remove(old_shd)
            
            shd = ET.Element(qn('shd'))
            shd.set(qn('val'), 'clear')
            shd.set(qn('color'), 'auto')
            
            if is_header:
                shd.set(qn('fill'), '003366') # Navy Blue UTN
                # Make header text White and Bold
                for p in cell.findall(qn('p')):
                    for r in p.findall(qn('r')):
                        rPr = r.find(qn('rPr'))
                        if rPr is None:
                            rPr = ET.Element(qn('rPr'))
                            r.insert(0, rPr)
                        if rPr.find(qn('b')) is None:
                            ET.SubElement(rPr, qn('b'))
                        color_el = rPr.find(qn('color'))
                        if color_el is None:
                            color_el = ET.SubElement(rPr, qn('color'))
                        color_el.set(qn('val'), 'FFFFFF')
            else:
                if r_idx % 2 == 0:
                    shd.set(qn('fill'), 'F8FAFC') # Subtle zebra
                else:
                    shd.set(qn('fill'), 'FFFFFF')
            
            tcPr.append(shd)

tree.write(doc_xml_path, xml_declaration=True, encoding='utf-8')

with zipfile.ZipFile(TMP_DOCX_STYLED, 'w', zipfile.ZIP_DEFLATED) as z_out:
    for root_dir, dirs, files in os.walk(ext_dir):
        for file in files:
            full_path = os.path.join(root_dir, file)
            arcname = os.path.relpath(full_path, ext_dir)
            z_out.write(full_path, arcname)

print("Styled DOCX written successfully:", TMP_DOCX_STYLED)

# 7. Convert DOCX to PDF with LibreOffice
subprocess.run([
    "libreoffice",
    "-env:UserInstallation=file:///tmp/lo_profile",
    "--headless",
    "--convert-to", "pdf",
    TMP_DOCX_STYLED,
    "--outdir", "/tmp"
], check=True)

print("PDF exported successfully to /tmp/plan_final_styled.pdf")
