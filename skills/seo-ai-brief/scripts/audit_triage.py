import csv
import sys
from collections import defaultdict

def triage_screaming_frog(csv_path):
    issues = defaultdict(list)

    with open(csv_path, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            url = row.get("Address", "")
            content_type = row.get("Content Type", "")
            if "text/html" not in content_type:
                continue

            status = row.get("Status Code", "")
            indexability = row.get("Indexability", "")
            title = row.get("Title 1", "")
            h1 = row.get("H1-1", "")
            words = int(row.get("Word Count", 0) or 0)

            if status.startswith("4"):
                issues["Broken Pages (4xx)"].append(url)
            if indexability != "Indexable":
                issues["Non-Indexable / Canonicalized URLs"].append(url)
            if not title or len(title) > 60 or len(title) < 30:
                issues["Title Length / Missing Issues"].append(f"{url} ({len(title)} chars)")
            if not h1 or len(h1) > 70:
                issues["H1 Missing or Over 70 Chars"].append(url)
            if indexability == "Indexable" and words < 250:
                issues["Thin / Low-Content Pages (<250 words)"].append(f"{url} ({words} words)")

    print("\n=== ADAL AGENT SEO AUDIT TRIAGE REPORT ===")
    for category, urls in issues.items():
        print(f"\n[{category}] — {len(urls)} URLs")
        for u in urls[:5]:
            print(f"  - {u}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/audit_triage.py internal_all.csv")
    else:
        triage_screaming_frog(sys.argv[1])
