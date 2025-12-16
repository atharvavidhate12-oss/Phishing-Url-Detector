from flask import Flask, request, jsonify
from detector import analyze_url

app = Flask(__name__)

@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL not provided"}), 400

    url = data["url"]
    score, risk = analyze_url(url)

    return jsonify({
        "url": url,
        "risk_score": score,
        "risk_level": risk
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
