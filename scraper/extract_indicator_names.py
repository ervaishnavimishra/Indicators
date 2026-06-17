import json

with open("data/tradingview_response.json", "r", encoding="utf-8") as f:
    data = json.load(f)

items = data["data"]["ideas"]["data"]["items"]

indicator_names = [item["name"] for item in items]

with open("data/indicator_names.txt", "w", encoding="utf-8") as f:
    for name in indicator_names:
        f.write(name + "\n")

print(f"Extracted {len(indicator_names)} indicator names")