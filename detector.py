import re
import joblib
from urllib.parse import urlparse

ml_model = joblib.load("phishing_model.pkl")

PHISHING_KEYWORDS = [
    "login", "verify", "update", "secure", "account",
    "bank", "confirm", "signin", "payment", "reset"
]

REGEX_PATTERNS = {
    "ip_address": r"https?://\d{1,3}(\.\d{1,3}){3}",
    "at_symbol": r"@",
    "long_url": r".{75,}",
    "multiple_subdomains": r"https?://([^/]+\.){3,}"
}

def domain_age_score(domain):
    if "-" in domain:
        return 15
    if domain.endswith((".tk", ".ml", ".ga", ".cf")):
        return 25
    return 5


def keyword_score(url):
    score = 0
    for word in PHISHING_KEYWORDS:
        if word in url.lower():
            score += 10
    return score

def regex_score(url):
    score = 0
    for pattern in REGEX_PATTERNS.values():
        if re.search(pattern, url):
            score += 15
    return score

def https_score(url):
    return 0 if url.startswith("https://") else 10

def ml_score(url):
    features = [[
        len(url),
        url.count('.'),
        sum(url.count(c) for c in ['@', '-', '?', '=']),
        int(any(k in url.lower() for k in PHISHING_KEYWORDS))
    ]]
    prediction = ml_model.predict(features)[0]
    return 30 if prediction == 1 else 0

def analyze_url(url):
    parsed = urlparse(url)
    domain = parsed.netloc

    score = 0
    score += keyword_score(url)
    score += regex_score(url)
    score += domain_age_score(domain)
    score += https_score(url)
    score += ml_score(url)  

    score = min(score, 100)

    if score >= 70:
        risk = "HIGH RISK ⚠️"
    elif score >= 40:
        risk = "MEDIUM RISK ⚠️"
    else:
        risk = "LOW RISK ✅"

    return score, risk

if __name__ == "__main__":
    url = input("Enter URL to analyze: ")
    score, risk = analyze_url(url)

    print("Analysis Result")
    print("---------------------")
    print(f"URL: {url}")
    print(f"Risk Score: {score}/100")
    print(f"Status: {risk}")
