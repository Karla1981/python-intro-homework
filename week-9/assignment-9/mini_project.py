# Mini-Project — Country Explorer CLI
import os
import requests

# Create a function to fetch countries
#def fetch_countries():
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")# Gets the api key and it stores it in api_key var

# If not api_key throw an error
if not API_KEY:
    print("Error: API_KEY is missing.")
    #return []
    
# Fetch URL:
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

# The API_KEY is sent with every request in an Authorization header
headers = {"Authorization": f"Bearer {API_KEY}"}
# Params tells tne API_KEY to send these four fields for each country
params = {"send_response_fields": "names.common, capitals, region, population"}

# try - exception 
try:
    response = requests.get(url, headers=headers, params=params)
    # Checks for the http status code and cratches the program if the request failed
    response.raise_for_status()

        # Countries var stores the extracted list of countries 
        # (parses the api's json text into python dictionaries)
    countries = response.json()["data"]["objects"]

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
    #return []
    exit()
    
# Parse into a cleaned list of dictionaries
cleaned = []

# iterate onver the extracted list of countries - test for 3 countries
for country in countries:# test -> [:3]

    # save 'capitals' in capital_list
    capital_list = country.get("capitals")

    cleaned.append({
        "name": country["names"]["common"],
        "capital": capital_list[0]["name"] if capital_list else "N/A",
        "region": country["region"],
        "poulation": country["population"]
    })
    # Append the list of 'cleaned' list of dics w/specified fields 
    print(cleaned)

# Display a menu in a while loop
while True:
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    
    # Make a choice
    choice = input("Choose an option from 1-3: ").strip()

    # Search by 'name' logic
    if choice == "1":
        search_name = input("Enter country name: ").strip().lower()

        # create var to add the matches
        matches = []

        # Loop trough all the countries
        for country in cleaned:
            if search_name in country["name"].lower():
                matches.append(country)
        if matches:
            print(f"Found matches: {matches}")
            print(" ")
        # print all matches if there's any
        if matches:
            print(f"Found: {len(matches)}")
            for match in matches:
                print(f"{match['name']} | Capital: {match['capital']} | Region: {match['region']} | Population: {match.get("population") if "population" in match else match.get("poulation", 0)}")
                print(" ")
        else:
            print(f"No countries found matching: {search_name}") # Population: {match['population']}
            print(" ")

    # Filter by 'region' logic
    elif choice == "2":
        filter_region = input("Enter a region, e.g. 'Africa', 'Asia', 'Europe': ").strip().lower()
        matches = [] # Save the found matches in 'matches' variable

        # Loop to find the countries that match the region
        for country in cleaned:
          # Compare if country['region'] is equal to filter_region
            if country["region"].lower() == filter_region:

                # Apend the found country to our 'matches' variable
                matches.append(country)
        
        # check for first item - helpped me find the misspelling poulation word in a country.
        print(matches[0])

        # This helps with the mispelling poulation word in country. 
        for country in matches:
            country["population"] = country.pop("poulation")

        # Print all countries in that region sorted by population (largest first)
        sorted_countries = sorted(matches, key=lambda match: match.get("population") if "population" in match else match.get("poulation", 0), reverse=True)

        # Print sorted countries
        if sorted_countries:
            print(f"Sorted countries: {filter_region.title()} sorted by population):")
            print(" ")
            for match in sorted_countries:
                print(f"{match['name']} | Capital: {match['capital']} |  Population: {match.get("population") if "population" in match else match.get("poulation", 0)}")#
                print(" ")
        else:
            print(f"No countries found in region '{filter_region}' ")
            print(" ")

    # Quit 
    elif choice == "3":
        print("Goodbye!")
        print(" ")
        break # exits the loop and ends the program
    
    # invalid choice
    else:
        print("Invalid choice. Choose 1, 2 or 3.")
        print(" ")
