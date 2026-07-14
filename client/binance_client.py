import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode

from config import API_KEY, API_SECRET, BASE_URL
from logger import log_request, log_response, log_error


class BinanceClient:

    def __init__(self):
        self.base_url = BASE_URL
        self.api_key = API_KEY
        self.api_secret = API_SECRET

    def create_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol, side, order_type, quantity, price=None):

        endpoint = "/fapi/v1/order"

        data = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        if order_type.upper() == "LIMIT":
            data["price"] = price
            data["timeInForce"] = "GTC"

        query_string = urlencode(data)

        signature = self.create_signature(query_string)

        url = f"{self.base_url}{endpoint}?{query_string}&signature={signature}"

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        log_request(data)

        try:

            response = requests.post(
                url,
                headers=headers,
                timeout=10
            )

            result = response.json()

            log_response(result)

            return result

        except requests.exceptions.RequestException as e:

            log_error(str(e))
            raise Exception("Network Error")