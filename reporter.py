import json

def save(results):
    with open("idor_report.json","w") as f:
        json.dump(results, f, indent=4)