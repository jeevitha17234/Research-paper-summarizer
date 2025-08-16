from pptx import Presentation
from pptx.util import Pt

def generate_rich_ppt_from_sections(sections_dict, paper_info, filename="output_summary.pptx", font_name="Calibri", font_size=14):
    prs = Presentation()

    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = "Paper Summary"
    title_slide.placeholders[1].text = ", ".join(paper_info.keys())

    for section, text in sections_dict.items():
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = section
        body = slide.shapes.placeholders[1].text_frame

        bullets = [s.strip() for s in text.split(". ") if s.strip()][:8]
        p = body.paragraphs[0]
        p.text = bullets[0]
        p.font.name = font_name
        p.font.size = Pt(font_size)
        for b in bullets[1:]:
            para = body.add_paragraph()
            para.text = b
            para.level = 1
            para.font.name = font_name
            para.font.size = Pt(font_size)

    prs.save(filename)
    print(f"Saved PPT: {filename}")
