import requests  # Install with 'pip install requests'

response = requests.get('https://catfact.ninja/fact')
data = response.json()

# print(data) # Shows the raw list or dictionary

print("Printing out a fact about cats using a API:")
print(data['fact'])  # Get a specific value from the dictionary

response = requests.get('https://ipwho.is/')
data = response.json()

lat = data['latitude']  # Getting the latitude value from the dictionary
long = data['longitude']  # Getting the longitude value from the dictionary
print("\nPrinting out the latitude, and longitude using a API: (", long, ",",lat, ")\n")

#response = requests.get('https://sunrise-sunset.org/api')

