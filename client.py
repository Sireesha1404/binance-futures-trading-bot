import logging
from binance.client import Client

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler("bot.log"), logging.StreamHandler()]
)

class BinanceTestnetClient:
    def _init_(self, api_key, api_secret):
        self.client = Client(api_key, api_secret, testnet=True)
        logging.info("Binance Futures Testnet Client initialized successfully.")

    def get_futures_client(self):
        return self.client
