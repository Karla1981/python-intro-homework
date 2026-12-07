# Access Specific JSON Fields
import requests
response = requests.get("https://api.agify.io/?name=michael")
data = response.json()
print(f"Name: {data.get('name')}")
print(f"Predicted age: {data.get('age')}")
if not data.get('birthday'):
    print(f"Birthday: Not available")
else:
    print(f"Birthday: {data.get('birthday')}")