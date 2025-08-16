from pathlib import Path
from config import CHUNK_WORDS
from utils.pdf_utils import extract_pages_and_images, detect_headings_from_pdf
from utils.embeddings import chunk_text_by_words, embed_chunks, sha1, embedder
from utils.rag_index import RAGIndex
from utils.text_processing import build_sections_for_paper
from utils.ppt_utils import generate_rich_ppt_from_sections

def index_papers_in_folder(folder_path):
    folder = Path(folder_path)
    pdfs = list(folder.glob("*.pdf"))
    if not pdfs:
        raise ValueError("No PDFs found.")

    dim = embedder.encode(["test"], convert_to_numpy=True).shape[1]
    rag = RAGIndex(dim)
    paper_info = {}

    for pdf in pdfs:
        pages_text, images_by_page = extract_pages_and_images(str(pdf))
        full_text, headings = detect_headings_from_pdf(str(pdf))
        if not full_text:
            full_text = " ".join(pages_text)

        chunks = chunk_text_by_words(full_text, CHUNK_WORDS)
        emb = embed_chunks(chunks, cache_key=sha1(str(pdf)))

        metadatas = [{
            "doc_id": pdf.stem,
            "file_path": str(pdf),
            "chunk_index": ci,
            "preview": chunk[:300]
        } for ci, chunk in enumerate(chunks)]

        rag.add(emb, metadatas, chunks)
        paper_info[pdf.stem] = {
            "path": str(pdf),
            "num_chunks": len(chunks),
            "images_by_page": images_by_page,
            "headings": headings
        }
    return rag, paper_info

if __name__ == "__main__":
    folder = r"./pdfs"
    rag, paper_info = index_papers_in_folder(folder)

    first_paper = next(iter(paper_info.keys()))
    full_text = " ".join(
        txt for md, txt in zip(rag.metadata, rag.chunk_texts) if md["doc_id"] == first_paper
    )
    sections_dict = build_sections_for_paper(full_text, paper_info[first_paper]["headings"], llm_fallback=True)
    generate_rich_ppt_from_sections(sections_dict, {first_paper: paper_info[first_paper]}, filename="paper_summary.pptx")
