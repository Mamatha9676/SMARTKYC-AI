# risk_model.py

import re

def predict_risk(data):
    """
    Simple risk prediction based on missing fields and document quality.
    Returns a dictionary with risk_label and risk_score.
    """
    missing_fields_count = data.get("missing_fields_count", 0)
    quality = data.get("quality", 0)  # 0 = poor, 1 = medium, 2 = good

    risk_score = 50
    risk_score += missing_fields_count * 20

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

    return {
        "risk_score": risk_score,
        "risk_label": risk_label
    }


def preprocess_kyc_data(data):
    """
    Preprocess KYC data before risk prediction.
    - Cleans ID number
    - Detects ID type (PAN, Aadhaar, Passport)
    """
    id_number = data.get("id_number", "").strip()
    id_type = None

    # Remove non-alphanumeric characters
    id_number_clean = re.sub(r'[^A-Za-z0-9]', '', id_number)

    # Detect PAN
    if re.fullmatch(r'[A-Z]{5}[0-9]{4}[A-Z]', id_number_clean.upper()):
        id_type = "PAN"
    # Detect Aadhar
    elif re.fullmatch(r'\d{12}', id_number_clean):
        id_type = "AADHAR"
    # Detect Passport
    elif re.fullmatch(r'[A-Z]{1}[0-9]{7}', id_number_clean.upper()):
        id_type = "PASSPORT"

    data["id_number"] = id_number_clean
    data["id_type"] = id_type

    return data
