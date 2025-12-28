from sklearn.ensemble import IsolationForest
import numpy as np

class WebsiteRiskAI:
    def __init__(self):
        self.model = IsolationForest(
            n_estimators=200,
            contamination=0.2,
            random_state=42
        )
        self.train()

    def train(self):
        # Simulated NORMAL website patterns
        normal_data = np.array([
            [25, 12, 1, 0, 0],
            [30, 15, 1, 0, 1],
            [35, 18, 1, 1, 0],
            [40, 20, 1, 0, 0],
            [45, 22, 1, 1, 0],
        ])
        self.model.fit(normal_data)

    def predict_risk(self, features):
        x = np.array([[
            features["url_length"],
            features["domain_length"],
            features["https"],
            features["digit_count"],
            features["suspicious_keywords"]
        ]])

        score = self.model.decision_function(x)[0]

        # Convert anomaly score to risk %
        ai_risk = int((0.5 - score) * 100)
        ai_risk = max(0, min(ai_risk, 100))

        return ai_risk
