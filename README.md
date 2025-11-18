# SmartKYC-AI: Intelligent KYC Verification System
AI-powered KYC Verification System
SmartKYC-AI is an intelligent Know Your Customer (KYC) automation platform that simplifies customer onboarding by automating ID document verification, OCR extraction, and risk scoring. The system helps financial institutions verify users faster, reduce fraud, and maintain regulatory compliance.
 Table of Contents:
- [Introduction](#introduction)  
- [Problem & Motivation](#problem--motivation)  
- [Solution Overview](#solution-overview)  
- [Core Features](#core-features)  
- [Technology Stack](#technology-stack)  
- [System Architecture](#system-architecture)  
- [Folder Structure](#folder-structure)  
- [Installation & Setup](#installation--setup)  
- [Usage](#usage)  
- [API Endpoints](#api-endpoints)  
- [Security & Compliance](#security--compliance)  
- [Scalability & Performance](#scalability--performance)  
- [Future Enhancements](#future-enhancements)  
- [Repository Link](#repository-link)  
- [License](#license)  

##Introduction:  
SmartKYC-AI is an AI-powered Know Your Customer (KYC) automation platform designed to make customer onboarding faster, smarter, and more secure for financial institutions. It automates document verification, data extraction, and risk analysis to reduce manual effort and error.

##Problem & Motivation  
KYC verification is time-consuming, error-prone and often frustrating for customers. SmartKYC-AI aims to solve these challenges by combining OCR, machine learning and automation, enabling near real-time verification while maintaining compliance.

##Solution Overview:
Users upload ID documents (eg. PAN, Aadhaar, Passport) via a secure web interface. The system extracts text using OCR, validates fields, uses an ML-based risk module to classify LOW/MEDIUM/HIGH risk, and stores results in a database for tracking. Administrators access a dashboard to monitor statuses.

#Core Features : 
1. **Automated Data Extraction** – OCR + preprocessing.  
2. **Real-Time Verification** – Instant feedback & verification status.  
3. **Risk Profiling** – ML model flags anomalies and assigns risk levels.  
4. **Admin Dashboard** – Monitor, approve/reject KYC submissions.  
5. **User Feedback System** – Instant status updates & corrective guidance.  
6. **Data Security** – Encryption, secure storage & compliance logging.

## Technology Stack  
- Backend: Python (Flask)  
- Frontend: HTML, CSS, JavaScript  
- OCR: Tesseract via pytesseract  
- ML: Scikit-learn / custom classifier  
- Database: MySQL (or SQLite for prototype)  
- Dev Tools: Git, Docker (optional)  
- Deployment: Cloud-ready (Render, Railway, Azure)

## System Architecture  
```text
User → Web Interface → Flask Backend  
      1 Preprocessing Module (OCR, image cleanup)  
      2 ML Risk Module (LOW/MEDIUM/HIGH)  
      3 Database (metadata & status)  
      4 JSON Response → Status Page
Folder structure:
SmartKYC-AI/
├── app.py
├── requirements.txt
├── risk_model.pkl
├── train_risk_model.py
├── ocr_utils.py
├── models.py
├── templates/
│   ├── index.html
│   ├── upload.html
│   └── dashboard.html
├── static/
│   └── styles.css
├── uploads/           ← user uploads (ignored by Git)
├── instance/          ← local DB/config (ignored by Git)
├── venv/              ← virtual environment (ignored by Git)
└── .gitignore
Installation & Setup:
Clone repository
  git clone https://github.com/Mamatha9676/SMARTKYC-AI.git
cd SMARTKYC-AI
Create virtual environment
 1.python -m venv venv
Activate venv
 2.venv\Scripts\activate
Install dependencies
    pip install -r requirements.txt
Install Tesseract OCR
Windows
Download installer (Add to PATH):
https://github.com/UB-Mannheim/tesseract/wiki
brew install tesseract
udo apt install tesseract-ocr libtesseract-dev
 Run the Application
flask run
Then open in browser:
 http://127.0.0.1:5000/upload
 http://127.0.0.1:5000/status/
<id>
 API Endpoints:
Endpoint	Method	Description
/upload	POST	Upload user document
/status/<id>	GET	Get status & risk score result
Features:
-Automatic ID detection (PAN, Aadhaar, Passport)
-OCR extraction using Tesseract
-ML-based risk scoring
-Admin dashboard for review
-JSON response for API usage
Secure file storage:
-Clean, modular Flask structure
Security & Compliance:
-HTTPS/TLS for data in transit
-File type & size validation
-Admin role-based access
-SQLite DB + environment configs
-Upload directory isolated and ignored by Git
-Audit logging for sensitive actions
 Scalability & Performance:
-Modular architecture (OCR → Risk Model → Storage)
-Asynchronous processing support
Future Enhancements:
-Aadhaar / PAN API verification
-Face matching & liveness detection
-Advanced deep-learning fraud detection
-Multi-language support
-Mobile app version
-Real-time alerts & analytics dashboard
Repository:
https://github.com/Mamatha9676/SMARTKYC-AI.git
