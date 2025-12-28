def calculate_confidence(rule_risk, ai_risk):
    diff = abs(rule_risk - ai_risk)

    # Smaller difference = higher confidence
    confidence = 100 - diff

    if confidence < 60:
        confidence = 60

    return confidence
