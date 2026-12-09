"""Bundled pure-Python PDF text extraction. No pip install required."""
import sys, json, io, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'vendor'))
from pypdf import PdfReader
warnings.filterwarnings('ignore')
try:
    pdf = PdfReader(io.BytesIO(sys.stdin.buffer.read()), strict=False)
    if pdf.is_encrypted and not pdf.decrypt(''):
        raise ValueError('Password-protected PDF is not supported.')
    pages = []
    for i, page in enumerate(pdf.pages[:100]):
        text = (page.extract_text() or '').strip()[:60000]
        if text: pages.append({'page': i+1, 'text': text})
        if sum(len(p['text']) for p in pages) > 400000: break
    print(json.dumps({'pages': pages, 'totalPages': len(pdf.pages), 'processedPages': min(len(pdf.pages), i+1) if len(pdf.pages) else 0}, ensure_ascii=True))
except Exception as exc:
    print(json.dumps({'error': str(exc)[:200]}))
