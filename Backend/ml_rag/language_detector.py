from langdetect import detect

def detect_language(text: str):
    return detect(text)