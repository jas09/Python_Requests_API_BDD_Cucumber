import os

import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth
import json

load_dotenv()
api_key = os.getenv("ATLASSIAN_API_KEY")

se = requests.session()
se.auth = ('azharulla.mohammed1701@gmail.com',api_key)

url = "https://neverabdicate.atlassian.net/rest/api/3/issue/RPS-1/transitions"
response1 = se.get(url)
print("Status Code:", response1.status_code)
print("Response:", response1.text)

url2 = "https://neverabdicate.atlassian.net/rest/api/3/issue/RPS-6/attachments"
headers = {"Accept": "application/json","X-Atlassian-Token": "no-check"}
files = {"file": ("AI_images.jpg", open("AI_images.jpg","rb"), "application-type")}
response2 = se.post(url2,headers=headers,files=files)
print("Status Code:", response2.status_code)
print("Response:", response2.text)

