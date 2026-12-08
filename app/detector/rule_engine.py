
import re

from app.detector.preprocessing import clean_email_text
from app.detector.preprocessing import extract_urls
from app.detector.url_analyzer import analyze_urls


PHISHING_KEYWORDS = {
    "verify your account": 15,
    "account suspended": 20,
    "password expired": 15,
    "confirm your password": 20,
    "update payment": 15,
    "unusual activity": 10,
    "limited time": 10,
    "claim your reward": 15,
    "congratulations": 5,
    "click here": 10,
    "security alert": 10,
    "bank account": 5
}

URGENCY_PATTERNS = [
    r"\bimmediately\b",
    r"\bact now\b",
    r"\burgent\b",
    r"\bwithin \d+ hours?\b",
    r"\baccount will be closed\b",
    r"\bfinal warning\b"
]

SENSITIVE_REQUEST_PATTERNS = [
    r"\benter your password\b",
    r"\bshare your otp\b",
    r"\bprovide your pin\b",
    r"\bconfirm your banking details\b",
    r"\bsend your credentials\b"
]


def analyze_email_rules(subject, body):
    combined_text = clean_email_text(
        f"{subject or ''} {body or ''}"
    )

    findings = []
    risk_score = 0

    # Suspicious keyword detection
    for keyword, weight in PHISHING_KEYWORDS.items():
        if keyword in combined_text:
            findings.append(
                f"Suspicious keyword detected: {keyword}"
            )
            risk_score += weight

    # Urgency detection
    for pattern in URGENCY_PATTERNS:
        if re.search(pattern, combined_text):
            findings.append("Urgency-related language detected")
            risk_score += 10

    # Sensitive information requests
    for pattern in SENSITIVE_REQUEST_PATTERNS:
        if re.search(pattern, combined_text):
            findings.append(
                "Request for sensitive information detected"
            )
            risk_score += 20

    # URL analysis
    urls = extract_urls(combined_text)
    url_analysis = analyze_urls(urls)

    if url_analysis["average_risk"] > 0:
        findings.append("Potentially suspicious URL characteristics found")
        risk_score += url_analysis["average_risk"] * 0.30

    risk_score = min(round(risk_score, 2), 100)

    if risk_score >= 60:
        verdict = "High Risk"
    elif risk_score >= 30:
        verdict = "Suspicious"
    else:
        verdict = "Low Risk"

    return {
        "risk_score": risk_score,
        "verdict": verdict,
        "findings": findings,
        "urls": url_analysis["results"],
        "total_urls": url_analysis["total_urls"]
    }
