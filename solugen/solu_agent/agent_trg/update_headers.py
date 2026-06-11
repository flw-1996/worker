#!/usr/bin/env python3
import sys
import zipfile
import os
import shutil
import re
from lxml import etree
from datetime import datetime

def update_headers(docx_path, executor='EZHILUX'):
    work_dir = '/tmp/docx_header_work'
    shutil.rmtree(work_dir, ignore_errors=True)
    
    with zipfile.ZipFile(docx_path, 'r') as z:
        z.extractall(work_dir)
    
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    today = datetime.now().strftime('%Y-%m-%d')
    
    for hdr_file in ['header1.xml', 'header2.xml', 'header3.xml']:
        hdr_path = f'{work_dir}/word/{hdr_file}'
        if os.path.exists(hdr_path):
            tree = etree.parse(hdr_path)
            root = tree.getroot()
            
            for instr in root.findall('.//w:instrText', ns):
                if instr.text and 'DOCPROPERTY' in instr.text:
                    instr.text = ' '
            
            for t in root.findall('.//w:t', ns):
                if t.text:
                    if t.text in ['Test Report Template', 'First Page Header', 'Authors:', 'N N1', 'N N2', 'N N3']:
                        t.text = ''
                    elif t.text == 'Template':
                        t.text = 'Test Report'
                    elif t.text == 'K':
                        t.text = 'PA1'
                    elif re.match(r'^\d{4}-\d{2}-\d{2}$', t.text):
                        t.text = today
                    elif 'ERALLNY' in t.text and 'Lars-Ola' in t.text:
                        t.text = executor
                    elif 'BNEWXGBI' in t.text:
                        t.text = ''
                    elif '14/002' in t.text:
                        t.text = ''
            
            tree.write(hdr_path, xml_declaration=True, encoding='UTF-8')
    
    shutil.make_archive('/tmp/docx_final', 'zip', work_dir)
    shutil.move('/tmp/docx_final.zip', docx_path)
    shutil.rmtree(work_dir, ignore_errors=True)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: update_headers.py <docx_file> [executor]")
        sys.exit(1)
    
    docx_file = sys.argv[1]
    executor = sys.argv[2] if len(sys.argv) > 2 else 'EZHILUX'
    update_headers(docx_file, executor)
    print(f"Headers updated: {docx_file}")
