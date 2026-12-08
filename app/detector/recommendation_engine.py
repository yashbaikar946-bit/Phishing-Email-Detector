
def generate_recommendations(result):

    recommendations = []

    final_analysis = result.get("final_analysis", {})
    sender_analysis = result.get("sender_analysis", {})
    rule_analysis = result.get("rule_analysis", {})
    ml_analysis = result.get("ml_analysis", {})

    verdict = final_analysis.get("verdict", "")

    sender_findings = sender_analysis.get("findings", [])
    rule_findings = rule_analysis.get("findings", [])
    urls = rule_analysis.get("urls", [])

    if verdict == "High Risk":
        recommendations.append(
            "Do not click links or open attachments in this email."
        )

    elif verdict == "Suspicious":
        recommendations.append(
            "Verify the email through the organization's official website or contact details."
        )

    else:
        recommendations.append(
            "No major indicators were detected, but verify unexpected requests independently."
        )

    if sender_findings:
        recommendations.append(
            "Check the sender's email address and verify the sender's identity."
        )

    if rule_findings:
        recommendations.append(
            "Review the suspicious language and requests identified in the email."
        )

    if urls:
        recommendations.append(
            "Avoid opening suspicious links. Navigate to the official website directly instead."
        )

    phishing_probability = ml_analysis.get(
        "phishing_probability", 0
    )

    if phishing_probability >= 60:
        recommendations.append(
            "The machine learning model detected elevated phishing indicators."
        )

    recommendations.append(
        "Never share passwords, OTPs, PINs or banking credentials through email links."
    )

    return list(dict.fromkeys(recommendations))
