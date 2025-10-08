from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import requests
import os
import json

from dotenv import load_dotenv
from src.logger import setup_logger

load_dotenv()

logger = setup_logger(name=__name__)

# GET https://api.mazii.net/api/get-note/{userId}/{page}/{limit}/created_at/1?keyword=
url = os.getenv("URL")
headers = {
    "authorization": os.getenv("AUTHORIZATION"),
    "accept": os.getenv("ACCEPT"),
}

# Retry
session = requests.Session()
retry_strategy = Retry(
    total=5,  # tổng số lần retry
    backoff_factor=1,  # delay = 1s, 2s, 4s...
    status_forcelist=[500, 502, 503, 504],  # retry nếu server lỗi
    allowed_methods=["GET", "POST"],  # retry cho các method này
)
adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("https://", adapter)
session.mount("http://", adapter)

try:
    r = session.get(url=url, headers=headers)
    r.raise_for_status()
    logger.info("Request successful!")

    deck = r.json()

    # Check null field
    for card in deck.get("data", []):
        for field, value in card.items():
            if value == "null" or value is None:
                logger.info(f"{card.get("name")} has {field} is null")
                value = ""

    with open(file="deck.json", mode="w", encoding="utf-8") as f:
        json.dump(obj=deck, fp=f, ensure_ascii=False, indent=2)

except requests.ConnectionError as e:
    logger.error(f"Error connection: {e}")
except json.JSONDecodeError as e:
    logger.error(f"Error decoding: {e}")
except Exception as e:
    logger.error(f"Error: {e}")
