import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

def get_client():
    client = Client(
        os.getenv("API_KEY"),
        os.getenv("API_SECRET")
    )

    client.FUTURES_URL = "https://testnet.binancefuture.com"

    return client