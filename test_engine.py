from feature_extraction import extract_features
from hybrid_risk import calculate_final_risk
from explanation import generate_explanation

url = input("Enter website URL: ")

features = extract_features(url)
final_risk, ai_risk, rule_risk = calculate_final_risk(features)
reasons = generate_explanation(features)

print("\n--- Website Analytics ---")
for k, v in features.items():
    print(f"{k}: {v}")

print("\n--- Risk Assessment ---")
print(f"AI Risk Score: {ai_risk}/100")
print(f"Rule-Based Risk Score: {rule_risk}/100")
print(f"Final Hybrid Risk Score: {final_risk}/100")

print("\n--- Explanation ---")
for r in reasons:
    print(f"- {r}")

if final_risk < 30:
    print("\nStatus: SAFE WEBSITE")
elif final_risk < 70:
    print("\nStatus: SUSPICIOUS WEBSITE")
else:
    print("\nStatus: HIGH RISK WEBSITE")
