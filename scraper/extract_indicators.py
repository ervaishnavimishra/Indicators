import requests
import json
import time

BASE_URL = "https://www.tradingview.com"
url = "https://www.tradingview.com/scripts/?component-data-only=1&script_type=indicators"

headers = {
    "User-Agent": "Mozilla/5.0"
}

all_indicators = []

while url:

    print(f"Fetching: {url}")

    response = requests.get(url, headers=headers)
    data = response.json()

    page_data = data["data"]["ideas"]["data"]

    for item in page_data["items"]:
        all_indicators.append(item["name"])

    next_page = page_data.get("next")
    if next_page:
        url = BASE_URL + next_page + "?component-data-only=1&script_type=indicators"
    else:
        url = None

    time.sleep(1)

print(f"\nTotal indicators collected: {len(all_indicators)}")

with open("data/all_indicator_names.json", "w", encoding="utf-8") as f:
    json.dump(all_indicators, f, indent=4, ensure_ascii=False)

print("Saved to data/all_indicator_names.json")