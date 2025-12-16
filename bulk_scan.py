import pandas as pd
from detector import analyze_url

df = pd.read_csv("urls.csv")

results = []
for url in df["url"]:
    score, risk = analyze_url(url)
    results.append((url, score, risk))

output = pd.DataFrame(results, columns=["URL", "Score", "Risk"])
output.to_csv("scan_results.csv", index=False)

print("✅ Bulk scan complete. Saved as scan_results.csv")
