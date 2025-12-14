from src.tools.http_request import HTTPRequest
from functools import lru_cache
from src.config import BITCOIN_PRICE_URL

@lru_cache
def get_bitcoin_price_retriever(url):
   return HTTPRequest(url)

def get_bitcoin_price():
    """
    get the bitcoin price
    :return:
    """
    bitcoin_price_retriever = get_bitcoin_price_retriever(BITCOIN_PRICE_URL)
    result = bitcoin_price_retriever.get()
    return {
        "symbol": "BTC",
        "price_usd": result["bitcoin"]["usd"],
        "source": "coingecko"
    }

if __name__ == '__main__':
    import asyncio
    print(asyncio.run(get_bitcoin_price()))






