import re

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)   # remove URLs
    text = re.sub(r"@\w+", "", text)             # remove mentions
    text = re.sub(r"#", "", text)                # remove hashtag symbol only
    text = re.sub(r"[^a-z0-9\s]", "", text)      # remove special characters
    text = re.sub(r"\s+", " ", text).strip()     # normalize spaces

    return text
