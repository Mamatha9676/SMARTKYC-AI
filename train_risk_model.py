import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Example training data — replace with real KYC data if available
documents = [
    "Customer has no prior issues, valid documents",
    "Documents suspicious, possible fraud",
    "Verified customer, low risk",
    "Multiple mismatches in documents"
]
labels = [0, 1, 0, 1]  # 0 = Low risk, 1 = High risk

# Convert text to numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents)

# Train model
model = LogisticRegression()
model.fit(X, labels)

# Save model and vectorizer
with open("risk_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Model and vectorizer trained and saved successfully!")
