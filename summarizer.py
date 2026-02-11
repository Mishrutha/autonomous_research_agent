import re

def summarize(text):
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    sentences = text.split(".")

    useful = [s.strip() for s in sentences if len(s) > 80]

    summary = ". ".join(useful[:3])
    return summary
