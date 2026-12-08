
def calculate_risk_score(rule_score, ml_score):
    rule_weight = 0.50
    ml_weight = 0.50

    final_score = (
        (rule_score * rule_weight) +
        (ml_score * ml_weight)
    )

    final_score = round(
        max(0, min(final_score, 100)), 2
    )

    if final_score >= 60:
        verdict = "High Risk"
        severity = "danger"

    elif final_score >= 30:
        verdict = "Suspicious"
        severity = "warning"

    else:
        verdict = "Low Risk"
        severity = "safe"

    return {
        "risk_score": final_score,
        "verdict": verdict,
        "severity": severity,
        "rule_score": rule_score,
        "ml_score": ml_score
    }
