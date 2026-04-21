import requests  # Install with 'pip install requests'

response = requests.get('https://catfact.ninja/fact')
data = response.json()

# print(data) # Shows the raw list or dictionary

print("Printing out a fact about cats using a API:")
print(data['fact'])  # Get a specific value from the dictionary

response = requests.get('https://ipwho.is/') # Free API
data = response.json()

lat = data['latitude']  # Getting the latitude value from the dictionary
long = data['longitude']  # Getting the longitude value from the dictionary
tzid = "est"
print("\nPrinting out the latitude, and longitude using a API: (", lat, ",",long, ")\n")


url = "https://api.sunrise-sunset.org/json" # Getting URL ready.
# Formatting URL so that the lat and long can be changing values.
params = {
    "lat": lat,
    "lng": long,
    "tzid": tzid
}

response = requests.get(url, params=params) # Putting the URL together.
data = response.json()

sunrise = data['results']['sunrise']
sunset = data['results']['sunset']

print("The sunrise is: ", sunrise, tzid, ".\nThe sunset is: ", sunset, tzid, ".\n") # Printing the sunrise and sunset.