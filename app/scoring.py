WEIGHTS = {
    "demand": 25, "growth": 20, "competition_gap": 20,
    "monetization": 15, "feasibility": 10, "language_fit": 10,
}

def score_opportunity(item) -> dict:
    score = sum(getattr(item, key) * weight for key, weight in WEIGHTS.items()) / 100
    return {
        "topic": item.topic,
        "niche": item.niche,
        "score": round(score, 1),
        "weights": WEIGHTS,
        "decision": "shortlist" if score >= 70 else "watch" if score >= 55 else "reject",
        "warning": "Check channel audience fit before assigning to the existing channel."
    }
