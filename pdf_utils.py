import fitz
from pathlib import Path
from config import CACHE_DIR

def extract_pages_and_images(pdf_path: str):
    doc = fitz.open(pdf_path)
    pages_text, images_by_page = [], {}
    base = CACHE_DIR / Path(pdf_path).stem
    base.mkdir(parents=True, exist_ok=True)

    for pno in range(len(doc)):
        page = doc[pno]
        text = page.get_text("text")
        pages_text.append(text)
        images_by_page[pno] = []

        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            pix = fitz.Pixmap(doc, xref)
            img_name = f"{base.stem}_p{pno+1}_img{img_index}.png"
            img_path = base / img_name

            if pix.n - pix.alpha < 4:
                pix.save(str(img_path))
            else:
                pix0 = fitz.Pixmap(fitz.csRGB, pix)
                pix0.save(str(img_path))
                pix0 = None
            pix = None
            images_by_page[pno].append(str(img_path))
    return pages_text, images_by_page


def detect_headings_from_pdf(pdf_path: str):
    doc = fitz.open(pdf_path)
    headings, full_text = [], ""

    for pno in range(len(doc)):
        page = doc[pno]
        d = page.get_text("dict")

        for block in d.get("blocks", []):
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    txt = span.get("text").strip()
                    size = span.get("size", 0)
                    if not txt:
                        continue
                    if size >= 11.5 and len(txt.split()) <= 8:
                        start_idx = len(full_text)
                        headings.append((txt, pno, start_idx))
                    full_text += txt + " "
    return full_text.strip(), headings
