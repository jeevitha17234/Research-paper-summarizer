import math
from config import DEFAULT_SECTIONS
from .llm_interface import llm_split_into_sections

def build_sections_for_paper(full_text, headings, llm_fallback=True):
    if headings and len(headings) >= 3:
        secmap = {s: [] for s in DEFAULT_SECTIONS}
        sentences = [s.strip() for s in full_text.split(". ") if s.strip()]
        for s in sentences:
            for sec in DEFAULT_SECTIONS:
                if sec.lower() in s.lower():
                    secmap[sec].append(s)
        if all(secmap[s] for s in DEFAULT_SECTIONS):
            return {sec: ". ".join(secmap[sec]) for sec in DEFAULT_SECTIONS}

    if llm_fallback:
        return llm_split_into_sections(full_text, sections=DEFAULT_SECTIONS)

    sentences = [s.strip() for s in full_text.split(". ") if s.strip()]
    per = math.ceil(len(sentences)/len(DEFAULT_SECTIONS))
    return {sec: ". ".join(sentences[i*per:(i+1)*per]) for i, sec in enumerate(DEFAULT_SECTIONS)}
