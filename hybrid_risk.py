from ai_model import WebsiteRiskModel
from rule_engine import rule_based_risk

model = WebsiteRiskModel()

def calculate_final_risk(features):
    ai_risk = model.predict_risk(features)
    rule_risk = rule_based_risk(features)

    # RULES must dominate for phishing URLs
    final_risk = int((0.4 * ai_risk) + (0.6 * rule_risk))

    return min(final_risk, 100), ai_risk, rule_risk
