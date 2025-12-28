from flask import Flask, render_template, request, jsonify, Response
from datetime import datetime
import csv

# Project modules
from feature_extraction import extract_features
from rule_engine import calculate_rule_risk
from ai_model import WebsiteRiskAI
from confidence import calculate_confidence
from database import init_db, save_scan, get_all_scans

app = Flask(__name__)

# Initialize database
init_db()

# Initialize AI model once
ai_model = WebsiteRiskAI()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    url = data.get("url", "")

    # 1️⃣ Feature extraction
    features = extract_features(url)

    # 2️⃣ Rule-based risk
    rule_risk, reasons = calculate_rule_risk(features)

    # 3️⃣ AI-based risk
    ai_risk = ai_model.predict_risk(features)

    # 4️⃣ Hybrid risk calculation
    final_risk = int(0.6 * rule_risk + 0.4 * ai_risk)

    # 5️⃣ Confidence score
    confidence = calculate_confidence(rule_risk, ai_risk)

    # 6️⃣ Status, category & threat type
    if final_risk < 30:
        status = "Safe Website"
        category = "Legitimate Website"
        threat_type = "None"

    elif final_risk < 70:
        status = "Suspicious Website"
        category = "Potentially Suspicious"
        threat_type = "Suspicious Behavior"

    else:
        status = "High Risk Website"
        category = "Phishing / High Risk"

        # Threat classification logic (explainable)
        if features.get("suspicious_keywords", 0) >= 2 and features.get("https", 0) == 0:
            threat_type = "Phishing"
        elif features.get("digit_count", 0) > 3 or features.get("hyphen_count", 0) >= 2:
            threat_type = "Impersonation / Fake Domain"
        else:
            threat_type = "Malicious Website"

    # 7️⃣ Timestamp
    scan_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    # 8️⃣ Save scan to database
    save_scan(
        url,
        final_risk,
        status,
        confidence,
        scan_time
    )

    # 9️⃣ Return analysis result
    return jsonify({
        "url": url,
        "final_risk": final_risk,
        "status": status,
        "category": category,
        "threat_type": threat_type,
        "confidence": confidence,
        "rule_risk": rule_risk,
        "ai_risk": ai_risk,
        "features": features,
        "reasons": reasons,
        "timestamp": scan_time
    })


@app.route("/history")
def history():
    scans = get_all_scans()
    return jsonify(scans)


@app.route("/risk-trend")
def risk_trend():
    scans = get_all_scans()

    times = [row[4] for row in scans][::-1]
    risks = [row[1] for row in scans][::-1]

    return jsonify({
        "labels": times,
        "values": risks
    })


@app.route("/export")
def export_csv():
    scans = get_all_scans()

    def generate():
        yield "URL,Final Risk,Status,Confidence,Scan Time\n"
        for row in scans:
            yield f"{row[0]},{row[1]},{row[2]},{row[3]},{row[4]}\n"

    return Response(
        generate(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=scan_report.csv"}
    )


if __name__ == "__main__":
    app.run(debug=True)
