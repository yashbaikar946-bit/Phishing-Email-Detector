
from app.detector.preprocessing import prepare_email_for_ml
from app.detector.rule_engine import analyze_email_rules
from app.detector.sender_analyzer import analyze_sender
from app.detector.ml_engine import PhishingMLDetector
from app.detector.risk_scoring import calculate_risk_score
from app.detector.recommendation_engine import generate_recommendations


class PhishingDetectionService:

    def __init__(self):
        self.ml_detector = PhishingMLDetector()

    def analyze_email(self, sender, subject, body, display_name=""):

        # Rule-Based Analysis
        rule_result = analyze_email_rules(subject, body)

        # Sender Analysis
        sender_result = analyze_sender(sender, display_name)

        # Load Trained ML Model
        self.ml_detector.load_model()

        # Prepare Email Text
        email_text = prepare_email_for_ml(subject, body)

        # Machine Learning Prediction
        ml_result = self.ml_detector.predict(email_text)

        # Calculate Combined Risk Score
        final_result = calculate_risk_score(
            rule_result["risk_score"],
            ml_result["phishing_probability"]
        )

        result = {
            "sender_analysis": sender_result,
            "rule_analysis": rule_result,
            "ml_analysis": ml_result,
            "final_analysis": final_result
        }

        # Generate Security Recommendations
        recommendations = generate_recommendations(result)

        result["recommendations"] = recommendations

        return result
