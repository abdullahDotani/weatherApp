import os
import requests
import json


city = input("Enter City Name : ")

#this part of url and API call
url=f"https://api.weatherapi.com/v1/current.json?key=8b3d5f61726048e2971202010262405&q={city}"

Rresult=requests.get(url)
weatherdic=json.loads(Rresult.text)
# print(weatherdic)
temp=weatherdic["current"]["temp_c"]

if temp>30:
    cond1="its hot pretty today"
elif temp<30:
    cond1="weather is pleasent today"
textt=f" current wether of city {city} is {temp}degree centigrade and {cond1}  "
print(textt)
os.system(f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{textt}\')"')




