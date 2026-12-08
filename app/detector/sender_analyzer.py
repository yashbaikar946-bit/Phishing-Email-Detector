
import re
from email.utils import parseaddr

FREE_EMAIL_PROVIDERS = {
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "rediffmail.com",
    "proton.me",
    "protonmail.com"
}

SUSPICIOUS_DOMAIN_PATTERNS = [
    r"secure.*account",
    r"account.*verify",
    r"login.*support",
    r"payment.*alert",
    r"bank.*security"
]


def analyze_sender(sender_email, display_name=""):
    findings = []
    risk_score = 0

    parsed_name, email_address = parseaddr(sender_email or "")

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not re.match(email_pattern, email_address):
        return {
            "sender": sender_email,
            "domain": None,
            "risk_score": 0,
            "findings": ["Invalid sender email address"]
        }

    local_part, domain = email_address.rsplit("@", 1)
    domain = domain.lower()

    if domain in FREE_EMAIL_PROVIDERS:
        findings.append("Sender uses a free email provider")
        risk_score += 5

    if any(
        re.search(pattern, domain)
        for pattern in SUSPICIOUS_DOMAIN_PATTERNS
    ):
        findings.append("Sender domain contains suspicious patterns")
        risk_score += 25

    if re.search(r"\d{4,}", domain):
        findings.append("Sender domain contains an unusual numeric pattern")
        risk_score += 15

    if len(domain) > 40:
        findings.append("Sender domain is unusually long")
        risk_score += 10

    if len(local_part) > 40:
        findings.append("Sender address has an unusually long username")
        risk_score += 10

    if display_name and email_address:
        display_domain = display_name.lower()

        if any(
            brand in display_domain
            for brand in ["paypal", "microsoft", "google", "amazon", "bank"]
        ) and not any(
            brand in domain
            for brand in ["paypal", "microsoft", "google", "amazon"]
        ):
            findings.append(
                "Display name may impersonate a known organization"
            )
            risk_score += 25

    return {
        "sender": email_address,
        "domain": domain,
        "risk_score": min(risk_score, 100),
        "findings": findings
    }
