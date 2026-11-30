import requests, os
from dotenv import load_dotenv
load_dotenv()
key = os.getenv("GEMINI_API_KEY")
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={key}"
data = {"contents": [{"parts": [{"text": "hi"}]}]}
res = requests.post(url, json=data)
print("STATUS:", res.status_code)
print("POORA JAWAB:")
print(res.text)
