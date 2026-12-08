
import re
import ipaddress
from urllib.parse import urlparse

SUSPICIOUS_SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "shorturl.at",
    "rb.gy"
}

SUSPICIOUS_TLDS = {
    ".xyz",
    ".top",
    ".click",
    ".work",
    ".buzz",
    ".rest"
}


def analyze_url(url):
    findings = []
    risk_score = 0

    if not isinstance(url, str) or not url.strip():
        return {
            "url": str(url),
            "risk_score": 0,
            "findings": ["Invalid or empty URL"]
        }

    url = url.strip()

    if url.lower().startswith("www."):
        url = "http://" + url

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("Invalid URL")

        domain = parsed.hostname.lower()

    except ValueError:
        return {
            "url": url,
            "risk_score": 0,
            "findings": ["Invalid URL format"]
        }

    if parsed.scheme == "http":
        findings.append("URL does not use HTTPS")
        risk_score += 10

    try:
        ipaddress.ip_address(domain)
        findings.append("URL uses an IP address instead of a domain")
        risk_score += 25
    except ValueError:
        pass

    if domain in SUSPICIOUS_SHORTENERS:
        findings.append("URL uses a known URL shortening service")
        risk_score += 20

    if any(domain.endswith(tld) for tld in SUSPICIOUS_TLDS):
        findings.append("Domain uses a less common top-level domain")
        risk_score += 15

    if "@" in url:
        findings.append("URL contains an @ symbol")
        risk_score += 20

    if len(url) > 100:
        findings.append("URL has an unusually long structure")
        risk_score += 10

    if domain.count("-") >= 3:
        findings.append("Domain contains multiple hyphens")
        risk_score += 10

    risk_score = min(risk_score, 100)

    return {
        "url": url,
        "domain": domain,
        "risk_score": risk_score,
        "findings": findings
    }


def analyze_urls(urls):
    results = [analyze_url(url) for url in urls]

    if not results:
        return {
            "total_urls": 0,
            "average_risk": 0,
            "results": []
        }

    average_risk = sum(
        result["risk_score"] for result in results
    ) / len(results)

    return {
        "total_urls": len(results),
        "average_risk": round(average_risk, 2),
        "results": results
    }
