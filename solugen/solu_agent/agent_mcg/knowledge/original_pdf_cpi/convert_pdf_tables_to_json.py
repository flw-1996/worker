import os
import json
import subprocess
import sys

def install_package(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import pdfplumber
except ImportError:
    print("Installing pdfplumber...")
    install_package("pdfplumber")
    import pdfplumber

try:
    import tiktoken
except ImportError:
    print("Installing tiktoken...")
    install_package("tiktoken")
    import tiktoken

def count_tokens(text):
    """计算文本的token数量"""
    try:
        encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(text))
    except:
        return len(text) // 4

def extract_tables_from_pdf(pdf_path, max_tokens=1024, overlap_ratio=0.2, progress_callback=None):
    """从PDF中提取表格并按token分块，支持重叠"""
    all_rows = []
    
    try:
        import warnings
        warnings.filterwarnings('ignore')
        
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            for page_num, page in enumerate(pdf.pages, 1):
                if progress_callback:
                    progress_callback(page_num, total_pages)
                
                tables = page.extract_tables()
                
                for table_idx, table in enumerate(tables):
                    if not table or len(table) < 2:
                        continue
                    
                    headers = table[0]
                    
                    for row_idx, row in enumerate(table[1:], 1):
                        if not row or all(cell is None or str(cell).strip() == '' for cell in row):
                            continue
                        
                        description = []
                        for header, cell in zip(headers, row):
                            if cell and str(cell).strip():
                                header_str = str(header).strip() if header else f"col{len(description)}"
                                description.append(f"{header_str}: {str(cell).strip()}")
                        
                        if description:
                            all_rows.append(" | ".join(description))
        
        # 按token分块，支持重叠
        chunks = {}
        chunk_idx = 1
        i = 0
        
        while i < len(all_rows):
            current_chunk = ""
            current_tokens = 0
            start_idx = i
            
            # 构建当前chunk
            while i < len(all_rows):
                row_text = all_rows[i]
                row_tokens = count_tokens(row_text)
                
                if current_tokens + row_tokens > max_tokens and current_chunk:
                    break
                
                if current_chunk:
                    current_chunk += "\n" + row_text
                else:
                    current_chunk = row_text
                current_tokens += row_tokens
                i += 1
            
            if current_chunk:
                chunks[f"chunk_{chunk_idx}"] = current_chunk.strip()
                chunk_idx += 1
            
            # 计算重叠起始位置
            if i < len(all_rows):
                overlap_tokens = int(max_tokens * overlap_ratio)
                i = start_idx + 1
                temp_tokens = 0
                
                # 找到重叠起始点
                while i < len(all_rows) and temp_tokens < (current_tokens - overlap_tokens):
                    temp_tokens += count_tokens(all_rows[i])
                    i += 1
    
    except Exception as e:
        print(f"Error processing {pdf_path}: {e}")
        return None
    
    return chunks

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(os.path.dirname(current_dir), "kiro_cli_format_json", "templates_pdf_cpi")
    
    # 清理输出目录
    if os.path.exists(output_dir):
        import shutil
        shutil.rmtree(output_dir)
        print(f"🗑️  Cleaned output directory")
    
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 获取所有PDF文件
    pdf_files = [f for f in os.listdir(current_dir) if f.endswith('.pdf')]
    
    if not pdf_files:
        print("No PDF files found")
        return
    
    print(f"Found {len(pdf_files)} PDF files")
    print(f"Output directory: {output_dir}")
    
    # 处理每个PDF
    for idx, pdf_file in enumerate(sorted(pdf_files), 1):
        print(f"\n[{idx}/{len(pdf_files)}] Processing: {pdf_file}", flush=True)
        pdf_path = os.path.join(current_dir, pdf_file)
        
        def progress(page, total):
            print(f"  Page {page}/{total}...", end='\r', flush=True)
        
        # 提取表格并分块
        chunks_data = extract_tables_from_pdf(pdf_path, max_tokens=1024, progress_callback=progress)
        
        if not chunks_data:
            print(f"  ⚠️  No tables extracted from {pdf_file}")
            continue
        
        # 生成输出文件名
        base_name = pdf_file.replace('.pdf', '').replace(' ', '_')
        output_file = os.path.join(output_dir, f"{base_name}.json")
        
        # 写入JSON文件
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(chunks_data, f, indent=2, ensure_ascii=False)
        
        print(f"  ✅ Created {len(chunks_data)} chunks (~1024 tokens, 20% overlap)")
        print(f"  Saved to: {output_file}")
    
    print(f"\n✅ All done! Processed {len(pdf_files)} PDF files")

if __name__ == "__main__":
    main()
