def generate_explanation(features):
    reasons = []

    if features["https"] == 0:
        reasons.append("Website does not use HTTPS")

    if features["suspicious_keywords"] > 0:
        reasons.append("Suspicious keywords found in URL")

    if features["special_char_count"] > 5:
        reasons.append("Excessive special characters detected")

    if features["url_length"] > 75:
        reasons.append("Unusually long URL")

    if not reasons:
        reasons.append("Website behavior appears normal")

    return reasons
