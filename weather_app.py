# Install request library
#pip install requests


import requests

# Url-Resource Location
url="https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current_weather=true"

response=requests.get(url)   # request.get(url)-sends a request to the API

data=response.json()   # response.json()-converts the API response to python dictionary format

print(data)   # displays the returned data