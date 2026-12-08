
# Phishing Email Detector

A Python and Flask-based web application that analyzes email content and identifies potential phishing emails using Machine Learning and rule-based detection.

## Project Overview

The Phishing Email Detector helps users evaluate suspicious emails by analyzing email content, sender information, and URLs. It calculates a risk score and classifies emails as Low Risk, Suspicious, or High Risk.

## Features

- Email phishing detection
- Machine Learning-based analysis
- Rule-based risk detection
- URL analysis
- Sender analysis
- Risk score calculation
- Email analysis history
- PDF report generation
- Admin login and dashboard
- Model training information

## Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Scikit-learn
- Pandas
- NumPy
- Joblib
- ReportLab

## Project Structure

```text
Phishing-Email-Detector/
│
├── app/
│   ├── detector/
│   ├── templates/
│   ├── static/
│   ├── routes.py
│   ├── database.py
│   └── __init__.py
│
├── data/
│   ├── dataset/
│   └── models/
│
├── docs/
├── create_admin.py
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Phishing-Email-Detector
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file in the project root and configure your own secret key:

```env
SECRET_KEY=your_own_secret_key
```

7. Train the Machine Learning model:

```bash
python -m app.detector.train_model
```

8. Create an admin account:

```bash
python create_admin.py
```

9. Run the application:

```bash
python run.py
```

10. Open in your browser:

```text
http://127.0.0.1:5000/
```

## Detection Categories

| Risk Score | Classification |
|---|---|
| 0–29.99% | Low Risk |
| 30–59.99% | Suspicious |
| 60–100% | High Risk |

## Security

- Password hashing for admin authentication
- Environment-based secret key
- Parameterized database queries
- Session-based admin authentication
- `.env` excluded from Git

## Disclaimer

This application is an educational cybersecurity project. Its predictions are not a guarantee that an email is safe or malicious. Users should independently verify suspicious messages.

## Author

Developed as an academic cybersecurity project.
