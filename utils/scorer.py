def calculate_score(keywords, numbers):
    score = 0

    # Keyword score
    score += len(keywords) * 10

    # Numeric signal boost
    for num in numbers:
        value = int(num.replace("+", "").replace(",", ""))
        if value >= 10000:
            score += 50
        elif value >= 1000:
            score += 30
        elif value >= 500:
            score += 20

    return min(score, 100)