import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()
print("API KEY:", os.getenv("BINANCE_API_KEY"))
def get_client():
    client = Client(
        os.getenv("BINANCE_API_KEY"),
        os.getenv("BINANCE_API_SECRET")
    )
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client
