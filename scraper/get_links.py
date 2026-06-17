import requests
import json

url = "https://www.tradingview.com/scripts/?component-data-only=1&script_type=indicators"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

data = response.json()

with open("data/tradingview_response.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Response saved to data/tradingview_response.json")