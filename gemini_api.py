import requests
import json
from dotenv import load_dotenv
import os

API_KEY = os.getenv("API_KEY")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

headers = {
    "Content-Type": "application/json"
}

data = {
    "contents": [{
        "parts": [{"text": "capital of india"}]
    }]
}

response = requests.post(URL, headers=headers, json=data)

if response.status_code == 200:
    print(response.json()["candidates"][0]["content"]["parts"][0]["text"])
else:
    print(f"Error: {response.status_code}, {response.text}")

