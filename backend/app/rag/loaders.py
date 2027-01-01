def extract_text(filename:str,content_type:str,data:bytes)->str:
    name=filename.lower()
    if name.endswith(('.txt','.md','.csv','.json')): return data.decode('utf-8',errors='replace')
    if name.endswith('.pdf'):
        from pypdf import PdfReader
        import io
        return '\n'.join(page.extract_text() or '' for page in PdfReader(io.BytesIO(data)).pages)
    if name.endswith('.docx'):
        from docx import Document
        import io
        return '\n'.join(p.text for p in Document(io.BytesIO(data)).paragraphs)
    raise ValueError('Supported file types: txt, md, csv, json, pdf, docx')
