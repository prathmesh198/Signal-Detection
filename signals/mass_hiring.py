from utils.fetcher import fetch_news
from utils.parser import extract_signals
from utils.scorer import calculate_score
from utils.storage import save_signal
from datetime import datetime

def detect_mass_hiring(company):
    articles = fetch_news(company)

    for article in articles:
        text = article["title"] + " " + article["summary"]

        keywords, numbers = extract_signals(text)

        if keywords:
            score = calculate_score(keywords, numbers)

            signal = {
                "company": company,
                "signal_type": "mass_hiring",
                "source_url": article["link"],
                "matched_keywords": keywords,
                "signal_score": score,
                "detected_at": datetime.utcnow().isoformat(),
                "reason": "Hiring-related keywords detected with numeric indicators"
            }

            save_signal(signal)