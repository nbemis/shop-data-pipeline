import requests
import json
from datetime import datetime


def extract_data(endpoint, filename):

    response = requests.get(endpoint)

    response.raise_for_status()

    data = response.json()

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

    file_path = f"data/raw/{filename}_{timestamp}.json"

    with open(file_path, "w") as f:
        json.dump(data, f)

    return file_path


extract_data(
    "https://fakestoreapi.com/products",
    "products"
)