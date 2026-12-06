#  Loop Through a JSON List
import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set REST_COUNTRIES_API_KEY and try again.")
    exit()
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)

# returns the json() response and is saved in the 'api_response' var
api_response = response.json()
countries = api_response["data"]["objects"]
#print("Status code: ", response.status_code)

for item in countries[:10]:
    print(item["names"]["common"])