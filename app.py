from flask import Flask, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import re
import os

# --- Initialize Flask ---
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kyc.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# --- Initialize DB ---
db = SQLAlchemy(app)

# --- UserKYC Model ---
class UserKYC(db.Model):
    __tablename__ = "user_kyc"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(256))
    dob = db.Column(db.String(50))
    address = db.Column(db.String(500))
    id_type = db.Column(db.String(50))
    id_number = db.Column(db.String(128))
    status = db.Column(db.String(50), default="Pending")
    risk_score = db.Column(db.Float, default=0.0)
    risk_label = db.Column(db.String(32), default="Unknown")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    document_path = db.Column(db.String(512))
    audit_log = db.Column(db.Text)

# --- Risk Prediction Functions ---
def predict_risk(data):
    missing_fields_count = data.get("missing_fields_count", 0)
    quality = data.get("quality", 0)

    risk_score = 50 + missing_fields_count * 20
    if quality == 0:
        risk_score += 20
    elif quality == 2:
        risk_score -= 10
    risk_score = max(0, min(100, risk_score))

    if risk_score >= 70:
        risk_label = "HIGH"
    elif risk_score >= 40:
        risk_label = "MEDIUM"
    else:
        risk_label = "LOW"

    return {"risk_score": risk_score, "risk_label": risk_label}

def preprocess_kyc_data(data):
    id_number = data.get("id_number", "").strip()
    id_type = None
    id_number_clean = re.sub(r'[^A-Za-z0-9]', '', id_number)  # removes . or spaces

    # PAN detection
    if re.fullmatch(r'[A-Z]{5}[0-9]{4}[A-Z]', id_number_clean.upper()) or "PAN" in id_number.upper():
        id_type = "PAN"
    # Aadhaar detection
    elif re.fullmatch(r'\d{12}', id_number_clean) or "ADHAR" in id_number.upper():
        id_type = "AADHAR"
    # Passport detection
    elif re.fullmatch(r'[A-Z]{1}[0-9]{7}', id_number_clean.upper()) or "PASSPORT" in id_number.upper():
        id_type = "PASSPORT"

    data["id_number"] = id_number_clean
    data["id_type"] = id_type
    return data


# --- Routes ---
@app.route("/", methods=["GET"])
def home():
    return """
    <h2>Welcome to SmartKYC-AI</h2>
    <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="file" required>
        <button type="submit">Upload KYC Document</button>
    </form>
    <p>After upload, you will be redirected to the status page.</p>
    """

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get('file')
    if not file:
        return "No file uploaded", 400

    os.makedirs("uploads", exist_ok=True)
    file_path = os.path.join("uploads", file.filename)
    file.save(file_path)

    # Dummy KYC extraction logic
    data = {
        "dob": "",
        "id_number": file.filename,
        "name": "Dummy Name",
        "missing_fields_count": 2,
        "quality": 0,
        "address": "Dummy Address"
    }

    data = preprocess_kyc_data(data)
    result = predict_risk(data)

    new_kyc = UserKYC(
        dob=data["dob"],
        id_number=data["id_number"],
        id_type=data["id_type"],
        name=data["name"],
        address=data["address"],
        risk_label=result["risk_label"],
        risk_score=result["risk_score"],
        status="Pending",
        document_path=file_path
    )

    db.session.add(new_kyc)
    db.session.commit()
    db.session.refresh(new_kyc)  # Ensure new_kyc.id is populated

    return redirect(url_for("status", id=new_kyc.id))

@app.route("/status/<int:id>", methods=["GET"])
def status(id):
    kyc = UserKYC.query.get_or_404(id)
    return jsonify({
        "id": kyc.id,
        "name": kyc.name,
        "dob": kyc.dob,
        "address": kyc.address,
        "id_number": kyc.id_number,
        "id_type": kyc.id_type,
        "risk_label": kyc.risk_label,
        "risk_score": kyc.risk_score,
        "status": kyc.status,
        "created_at": kyc.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "document_path": kyc.document_path
    })

# --- Main ---
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
