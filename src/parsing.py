from io import BytesIO
from pathlib import Path
import fitz
import docx2txt

def parse_resume(name, data):
    if len(data)>10*1024*1024: raise ValueError('File exceeds 10 MB')
    ext=Path(name).suffix.lower()
    if ext=='.txt': text=data.decode('utf-8-sig')
    elif ext=='.pdf':
        with fitz.open(stream=data,filetype='pdf') as doc:
            text='\n'.join(p.get_text() for p in doc)
    elif ext=='.docx': text=docx2txt.process(BytesIO(data))
    else: raise ValueError('Unsupported file format')
    if not text.strip(): raise ValueError('No extractable text. Scanned PDFs require OCR first.')
    return text.strip()
