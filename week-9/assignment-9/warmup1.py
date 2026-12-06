# Make Your First API Request
import requests
response = requests.get("https://api.agify.io/?name=michael")
#print(response)
print(f"Status code: {response.status_code}")
print(f"Response: {response.json()}")