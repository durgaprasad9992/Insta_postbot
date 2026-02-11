import base64
import requests
import os


def upload_imgbb(image_path):
    with open(image_path, "rb") as f:
        encoded = base64.b64encode(f.read())

    url = "https://api.imgbb.com/1/upload"
    payload = {
        "key": os.getenv("IMGBB_API_KEY"),
        "image": encoded
    }

    res = requests.post(url, payload)
    data = res.json()

    return data["data"]["url"]
