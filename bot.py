import requests
import time
import os

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = "@garimpo_vip"

def enviar(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": msg
    }
    requests.post(url, data=data)

while True:
    enviar("🔥 Garimpo VIP ativo!\nNovas ofertas em breve.")
    time.sleep(3600)
