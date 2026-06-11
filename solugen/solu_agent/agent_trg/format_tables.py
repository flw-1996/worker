#!/usr/bin/env python3
import sys
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def format_tables(docx_path):
    doc = Document(docx_path)
    
    for table in doc.tables:
        tbl = table._element
        tblPr = tbl.tblPr if tbl.tblPr is not None else OxmlElement('w:tblPr')
        if tbl.tblPr is None:
            tbl.insert(0, tblPr)
        
        tblBorders = OxmlElement('w:tblBorders')
        for border_name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
            border = OxmlElement(f'w:{border_name}')
            border.set(qn('w:val'), 'single')
            border.set(qn('w:sz'), '12')
            border.set(qn('w:color'), '000000')
            tblBorders.append(border)
        tblPr.append(tblBorders)
        
        if len(table.rows) > 0:
            for cell in table.rows[0].cells:
                tcPr = cell._element.get_or_add_tcPr()
                shd = OxmlElement('w:shd')
                shd.set(qn('w:fill'), 'D9D9D9')
                tcPr.append(shd)
                for paragraph in cell.paragraphs:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.save(docx_path)

def add_page_breaks(docx_path):
    doc = Document(docx_path)
    contents_found = False
    intro_found = False
    
    for para in doc.paragraphs:
        if para.text == 'Contents' and not contents_found:
            pPr = para._element.get_or_add_pPr()
            pageBreak = OxmlElement('w:pageBreakBefore')
            pageBreak.set(qn('w:val'), 'true')
            pPr.insert(0, pageBreak)
            contents_found = True
        elif para.text == 'Introduction' and para.style.name == 'Heading 1' and not intro_found:
            pPr = para._element.get_or_add_pPr()
            pageBreak = OxmlElement('w:pageBreakBefore')
            pageBreak.set(qn('w:val'), 'true')
            pPr.insert(0, pageBreak)
            intro_found = True
    
    doc.save(docx_path)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: format_doc.py <docx_file>")
        sys.exit(1)
    
    docx_file = sys.argv[1]
    format_tables(docx_file)
    add_page_breaks(docx_file)
    print(f"Document formatted: {docx_file}")
