from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class UserKYC(db.Model):
    __tablename__ = "user_kyc"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(256))
    dob = db.Column(db.String(50))
    address = db.Column(db.String(500))
    id_type = db.Column(db.String(50))      # PAN, Aadhaar, Passport
    id_number = db.Column(db.String(128))
    status = db.Column(db.String(50), default="Pending")  # Pending, Verified, Rejected
    risk_score = db.Column(db.Float, default=0.0)
    risk_label = db.Column(db.String(32), default="Unknown")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    document_path = db.Column(db.String(512))
    audit_log = db.Column(db.Text)  # JSON/text explaining decisions
