def calculate_rule_risk(features):
    risk = 0
    reasons = []

    if features["https"] == 0:
        risk += 30
        reasons.append("Website does not use HTTPS")

    if features["suspicious_keywords"] >= 1:
        risk += 25
        reasons.append("Suspicious keywords found in URL")

    if features["digit_count"] >= 3:
        risk += 20
        reasons.append("Digits detected in URL (possible phishing pattern)")

    if features["url_length"] > 60:
        risk += 15
        reasons.append("Unusually long URL")

    if features["special_char_count"] > 4:
        risk += 10
        reasons.append("Excessive special characters detected")

    return min(risk, 100), reasons
