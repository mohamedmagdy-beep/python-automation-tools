# pip install requests
import requests
city = input("Enter city: ")
url = f"https://wttr.in/{city}?format=3"
print(requests.get(url).text)
