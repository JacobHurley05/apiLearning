import requests  # Install with 'pip install requests'

response = requests.get('https://catfact.ninja/fact')
data = response.json()

# print(data) # Shows the raw list or dictionary

print(data['fact'])  # Get a specific value from the dictionary
