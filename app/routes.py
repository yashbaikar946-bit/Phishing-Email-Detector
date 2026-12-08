
from io import BytesIO
from functools import wraps

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_file
)

from app.detector.detection_service import PhishingDetectionService
from app.detector.pdf_generator import generate_pdf_report

from app.history_manager import (
    save_analysis,
    get_analysis_history,
    get_analysis_by_id
)

from app.model_manager import (
    get_latest_model_information,
    get_all_model_information
)

from app.admin_manager import verify_admin

main = Blueprint("main", __name__)


def admin_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if not session.get("admin_logged_in"):
            flash("Please login as administrator first.", "error")
            return redirect(url_for("main.admin_login"))

        return route_function(*args, **kwargs)

    return wrapper


@main.route("/")
def home():

    model_info = get_latest_model_information()
    records = get_analysis_history()

    return render_template(
        "index.html",
        model_info=model_info,
        total_analyses=len(records)
    )


@main.route("/analyze", methods=["POST"])
def analyze_email():

    sender = request.form.get("sender", "").strip()
    display_name = request.form.get("display_name", "").strip()
    subject = request.form.get("subject", "").strip()
    body = request.form.get("body", "").strip()

    if not sender or not subject or not body:
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("main.home"))

    try:
        detector = PhishingDetectionService()

        result = detector.analyze_email(
            sender,
            subject,
            body,
            display_name
        )

        save_analysis(sender, subject, result)

        session["latest_analysis"] = {
            "sender": sender,
            "subject": subject,
            "result": result
        }

        return render_template(
            "result.html",
            result=result,
            sender=sender,
            subject=subject
        )

    except FileNotFoundError:
        flash("ML model not found. Please train the model first.", "error")
        return redirect(url_for("main.home"))

    except Exception:
        flash("Email analysis could not be completed.", "error")
        return redirect(url_for("main.home"))


@main.route("/download-report")
def download_report():

    analysis = session.get("latest_analysis")

    if not analysis:
        flash("Please analyze an email before downloading a report.", "error")
        return redirect(url_for("main.home"))

    pdf_data = generate_pdf_report(
        analysis["sender"],
        analysis["subject"],
        analysis["result"]
    )

    return send_file(
        BytesIO(pdf_data),
        mimetype="application/pdf",
        as_attachment=True,
        download_name="phishing_analysis_report.pdf"
    )


@main.route("/history")
@admin_required
def history():

    records = get_analysis_history()

    return render_template("history.html", records=records)


@main.route("/report/<int:analysis_id>")
@admin_required
def report(analysis_id):

    record = get_analysis_by_id(analysis_id)

    if record is None:
        flash("Analysis record not found.", "error")
        return redirect(url_for("main.history"))

    return render_template("report.html", record=record)


@main.route("/model-history")
@admin_required
def model_history():

    records = get_all_model_information()

    return render_template(
        "model_history.html",
        records=records
    )


@main.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if session.get("admin_logged_in"):
        return redirect(url_for("main.admin_dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if verify_admin(username, password):

            session.clear()
            session["admin_logged_in"] = True
            session["admin_username"] = username

            flash("Admin login successful.", "success")

            return redirect(url_for("main.admin_dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("admin_login.html")


@main.route("/admin/logout")
@admin_required
def admin_logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("main.admin_login"))


@main.route("/admin-dashboard")
@admin_required
def admin_dashboard():

    records = get_analysis_history()

    total_analyses = len(records)

    high_risk_count = sum(
        1 for record in records
        if record["verdict"] == "High Risk"
    )

    suspicious_count = sum(
        1 for record in records
        if record["verdict"] == "Suspicious"
    )

    low_risk_count = sum(
        1 for record in records
        if record["verdict"] == "Low Risk"
    )

    model_info = get_latest_model_information()

    return render_template(
        "admin_dashboard.html",
        total_analyses=total_analyses,
        high_risk_count=high_risk_count,
        suspicious_count=suspicious_count,
        low_risk_count=low_risk_count,
        model_info=model_info
    )


@main.route("/about")
def about():

    return render_template("about.html")
