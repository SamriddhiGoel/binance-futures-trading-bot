from dotenv import load_dotenv
from binance.client import Client
import os

load_dotenv()

api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

if not api_key or not api_secret:
    raise Exception("Missing API keys in .env")

client = Client(
    api_key,
    api_secret,
    testnet=True
)

client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"