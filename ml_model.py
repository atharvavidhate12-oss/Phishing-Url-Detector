import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import joblib

def extract_features(url):
    return [
        len(url),
        url.count('.'),
        sum(url.count(c) for c in ['@', '-', '?', '=']),
        int(any(k in url.lower() for k in ["login", "secure", "bank", "verify"]))
    ]

# Sample dataset (demo)
data = {
    "url": [
        "https://google.com",
        "http://secure-login-bank.tk",
        "https://github.com",
        "http://verify-account-paypal.ml"
    ],
    "label": [0, 1, 0, 1]
}

df = pd.DataFrame(data)
X = df["url"].apply(extract_features).tolist()
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "phishing_model.pkl")
print("✅ ML Model Trained & Saved")
