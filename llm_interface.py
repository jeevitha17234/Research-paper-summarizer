import json

def llm_complete(prompt: str):
    raise NotImplementedError("Hook up your LLM API here.")

def llm_split_into_sections(full_text, sections):
    prompt = (
        f"Split the text into {', '.join(sections)}. "
        "Return JSON with each section as a key."
    )
    response = llm_complete(prompt + "\n\n" + full_text[:15000])
    try:
        return json.loads(str(response))
    except Exception:
        return {sec: "Content not available." for sec in sections}
