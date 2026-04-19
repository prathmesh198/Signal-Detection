import re

HIRING_KEYWORDS = [
    "hiring", "recruiting", "expansion", "scale up",
    "engineering hiring", "campus drive", "job openings"
]

def extract_signals(text):
    text_lower = text.lower()

    matched_keywords = [kw for kw in HIRING_KEYWORDS if kw in text_lower]

    # Detect numbers like 500, 1000+, 10,000
    numbers = re.findall(r'\b\d{3,5}\+?\b', text)

    return matched_keywords, numbers