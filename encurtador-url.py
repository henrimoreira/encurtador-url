import requests
from dotenv import load_dotenv
import os

load_dotenv()

url = input("Link da URL que deseja encurtar: ")
api_key = os.getenv("api_key")

api_url = f"https://cutt.ly/api/api.php?key={api_key}&short={url}"

data = requests.get(api_url).json()["url"]

if data["status"] == 7:
	shortened_url = data["shortLink"]
	print("URL encurtada:", shortened_url)
else:
	print("[!] Erro ao encurtar URL:", data)