import requests

SHIPBUBBLE_API_KEY = "your_shipbubble_api_key_here"
SHIPBUBBLE_BASE_URL = "https://api.shipbubble.com/v1"

def get_available_delivery_options(user_location):
    headers = {
        "Authorization": f"Bearer {SHIPBUBBLE_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "destination": {
            "address": user_location["address"],
            "city": user_location["city"],
            "state": user_location["state"],
            "zip_code": user_location["zip_code"],
            "country": user_location["country"]
        }
    }

    try:
        response = requests.post(f"{SHIPBUBBLE_BASE_URL}/rates", json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()

        delivery_options = []
        for item in data["rates"]:
            delivery_options.append({
                "provider_name": item["provider"],
                "delivery_type": item["service_type"],
                "price": item["cost"],
                "estimated_time": item["estimated_delivery_time"]
            })

        return delivery_options

    except requests.exceptions.RequestException:
        return []
