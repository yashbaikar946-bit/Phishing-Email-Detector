# PHISHING EMAIL DETECTOR
## Complete Project Development Blueprint

**Project Category:** Cybersecurity  
**Project Type:** Web-Based Application  
**Development Language:** Python  
**Framework:** Flask  
**Detection Approach:** Hybrid Detection (Rule-Based + Machine Learning)  
**Database:** SQLite  
**Frontend:** HTML5 + CSS3

---

# PHASE 01 – PROJECT OVERVIEW

### 1.1 Project Introduction

Phishing Email Detector is a cybersecurity application designed to identify potentially malicious and fraudulent emails.

The application analyzes email content, sender information, suspicious keywords, embedded URLs and other indicators to determine whether an email is legitimate or potentially a phishing attempt.

The system combines rule-based detection techniques with a machine learning model to provide an overall risk assessment.

### 1.2 Problem Statement

Phishing emails are commonly used to trick users into revealing sensitive information, accessing fraudulent websites or performing unsafe actions.

Traditional manual identification can be difficult because phishing emails may appear similar to legitimate communications.

This project aims to develop an automated email analysis system that helps users recognize suspicious emails.

### 1.3 Project Objectives

1. Identify potentially fraudulent emails.
2. Analyze suspicious keywords and phrases.
3. Detect potentially dangerous URL patterns.
4. Analyze sender address characteristics.
5. Implement machine learning-based email classification.
6. Generate a combined phishing risk score.
7. Maintain previous analysis records.
8. Provide a simple and understandable detection report.

---

# PHASE 02 – PROJECT SCOPE

### 2.1 Included Features

- Manual email content submission.
- Email subject and sender analysis.
- Suspicious keyword identification.
- URL extraction and analysis.
- Rule-based detection.
- Machine learning classification.
- Combined risk scoring.
- Result classification.
- Analysis history.
- Detailed detection report.

### 2.2 Project Limitations

- The initial version will not connect directly to Gmail or Outlook.
- Users must manually submit email content.
- URL analysis will be performed without opening suspicious links.
- The system cannot guarantee that every phishing email will be detected.
- Detection accuracy depends on the quality of the training dataset and detection rules.

---

# PHASE 03 – TECHNOLOGY STACK

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Flask | Web application backend |
| HTML5 | Website structure |
| CSS3 | User interface design |
| Scikit-learn | Machine learning |
| Pandas | Dataset processing |
| SQLite | Database |
| Regex | Pattern identification |
| Joblib | Saving trained ML model |
| Git & GitHub | Version control |

No JavaScript is required for the planned application.

---

# PHASE 04 – SYSTEM ARCHITECTURE

### 4.1 Architecture Overview

The system will contain five major layers:

1. Presentation Layer
2. Application Layer
3. Detection Layer
4. Machine Learning Layer
5. Database Layer

### 4.2 Application Workflow

User Input → Flask Backend → Input Processing → Rule-Based Analysis + ML Prediction → Risk Score Calculation → Final Classification → Database Storage → Result Display.

### 4.3 Detection Architecture

The submitted email will be processed through two independent detection engines.

**Engine A: Rule-Based Detection**
- Suspicious keyword identification.
- URL pattern analysis.
- Sender address checks.
- Urgency and impersonation indicators.
- Other suspicious content patterns.

**Engine B: Machine Learning Detection**
- Email text preprocessing.
- Text vectorization using TF-IDF.
- Classification using a trained Logistic Regression model.
- Phishing probability calculation.

**Final Engine: Hybrid Risk Assessment**

Both engines will contribute to the final risk score.

Initial scoring design:

Rule-Based Risk: 50%

Machine Learning Risk: 50%

Final Risk Score = (Rule Risk × 0.50) + (ML Risk × 0.50)

These weights and classification thresholds will be configurable and evaluated during testing.

---

# PHASE 05 – FUNCTIONAL MODULES

### Module 1: Email Input Module
- Accept sender email address.
- Accept email subject.
- Accept email body.
- Validate user input.

### Module 2: Email Preprocessing Module
- Normalize text.
- Remove unnecessary formatting.
- Prepare email text for analysis.
- Extract relevant text features.

### Module 3: Suspicious Keyword Detector
Identify indicators such as:
- Urgent account verification.
- Password confirmation requests.
- Suspicious payment requests.
- Unexpected account warnings.
- Unusual requests for sensitive information.

### Module 4: URL Analysis Module
- Extract URLs from email content.
- Identify suspicious URL characteristics.
- Detect misleading domain patterns.
- Check for unusual URL structures.
- Never open or automatically visit submitted links.

### Module 5: Sender Analysis Module
- Validate sender address format.
- Identify suspicious domain characteristics.
- Check for possible brand impersonation indicators.
- Identify mismatches between sender identity and email content.

### Module 6: Machine Learning Module
- Prepare labelled email dataset.
- Clean and preprocess email text.
- Convert text into numerical features using TF-IDF.
- Train Logistic Regression classifier.
- Evaluate model performance.
- Save the trained model.

### Module 7: Hybrid Risk Scoring Module
- Receive rule-based risk score.
- Receive ML phishing probability.
- Combine both results.
- Generate final risk score.
- Determine final classification.

### Module 8: Result & Report Module
Display:
- Final classification.
- Risk percentage.
- Suspicious indicators.
- Detected URLs.
- Rule-based findings.
- ML prediction.
- Analysis timestamp.

### Module 9: Analysis History Module
- Store analysis records.
- Display previous results.
- View individual analysis reports.
- Delete selected history records.

---

# PHASE 06 – DATABASE DESIGN

**Database:** SQLite

### Table 1: analysis_history

| Field | Description |
|---|---|
| id | Primary key |
| sender_email | Submitted sender |
| subject | Email subject |
| risk_score | Final risk percentage |
| verdict | Final classification |
| rule_score | Rule-based score |
| ml_score | ML probability |
| indicators | Detection findings |
| analyzed_at | Analysis timestamp |

The initial design will store extracted findings and analysis metadata rather than retaining the complete email body by default.

### Table 2: model_information

| Field | Description |
|---|---|
| id | Primary key |
| model_name | ML model name |
| model_version | Model version |
| accuracy | Evaluation accuracy |
| trained_at | Training timestamp |

---

# PHASE 07 – RESULT CLASSIFICATION

Initial classification thresholds:

| Risk Score | Classification |
|---|---|
| 0–29 | Low Risk |
| 30–59 | Suspicious |
| 60–100 | High Risk |

These thresholds will be evaluated and adjusted during testing.

The application will communicate that a low-risk result does not guarantee an email is safe.

---

# PHASE 08 – USER INTERFACE DESIGN

### Planned Pages

1. Home / Dashboard
2. Email Analysis Page
3. Analysis Result Page
4. Analysis History Page
5. Detailed Report Page
6. About Project Page

### Design Direction

- Professional cybersecurity dashboard.
- Dark navy and blue visual theme.
- Clear risk indicators.
- Simple navigation.
- Readable result reports.
- Responsive layout using CSS.

---

# PHASE 09 – MACHINE LEARNING DEVELOPMENT

### Model Selection

**Algorithm:** Logistic Regression

### Planned ML Pipeline

1. Dataset collection.
2. Dataset inspection.
3. Data cleaning.
4. Duplicate removal.
5. Label verification.
6. Train-test split.
7. TF-IDF vectorization.
8. Model training.
9. Model evaluation.
10. Model serialization.

### Evaluation Metrics

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion Matrix.

The model will be evaluated on unseen test data. Accuracy will not be assumed in advance.

---

# PHASE 10 – SECURITY CONSIDERATIONS

- Validate all user inputs.
- Use parameterized database queries.
- Escape user-submitted content before displaying it.
- Never automatically open submitted URLs.
- Avoid storing unnecessary personal information.
- Keep application secrets outside source code.
- Restrict uploaded file functionality in the initial version.
- Protect database operations against invalid input.

---

# PHASE 11 – TESTING STRATEGY

### Functional Testing
- Empty input validation.
- Valid email submission.
- Suspicious email analysis.
- URL extraction.
- Sender validation.
- Result generation.

### ML Testing
- Model loading.
- Prediction testing.
- Unseen dataset evaluation.
- Classification performance.

### Database Testing
- Record insertion.
- History retrieval.
- Record deletion.
- Database error handling.

### Application Testing
- Flask application startup.
- Page navigation.
- Form submission.
- Result display.
- Error handling.

---

# PHASE 12 – DEPLOYMENT

Planned deployment stages:

1. Local development.
2. Application integration.
3. Model integration.
4. Database integration.
5. Final testing.
6. GitHub repository upload.
7. Deployment preparation.
8. Project documentation.

---

# PHASE 13 – FINAL DELIVERABLES

1. Complete Python source code.
2. Flask web application.
3. HTML and CSS interface.
4. Rule-based detection engine.
5. Trained machine learning model.
6. SQLite database.
7. Analysis history.
8. Testing documentation.
9. README documentation.
10. GitHub repository.

---

## FINAL PROJECT GOAL

To develop a functional, user-friendly and educational cybersecurity application that combines rule-based techniques and machine learning to identify potentially malicious phishing emails and provide understandable risk assessments.