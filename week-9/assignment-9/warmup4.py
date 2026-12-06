import os
import requests
# Handle Request Errors
def fetch_countries():
    API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not API_KEY:
        print("Error: the RESTCOUNTRIES_API_KEY is missing.")
        return []
    headers = {"Authorization": f"Bearer {API_KEY}"}
    params ={
        "response_fields": "names.common, capitals, population",
        "limit": 10
    }
    # Expected with this fail with this URL / with error: requests.exceptions.RequestException
    url = "https://thisurldoesnotexist.example.com"

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        countries = response.json()["data"]["objects"]
    except requests.exceptions.RequestException:
        print(f"Error: Could not reach the server. Check your connection and try again.")
        return []
    cleaned = []
    for item in countries:
        capitals_list = countries.get("capitals")
        cleaned.append({
            "name": item["name"]["common"],
            "capital": capitals_list[0]["name"] if capitals_list else "N/A"
        })  
    return cleaned
print(f"Countries: {fetch_countries()}")