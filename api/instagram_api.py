import requests
import os


def post_instagram(image_url, caption):
    ig_user_id = os.getenv("IG_USER_ID")
    access_token = os.getenv("IG_ACCESS_TOKEN")

    create_url = f"https://graph.facebook.com/v24.0/{ig_user_id}/media"

    payload = {
        "image_url": image_url,
        "caption": caption,
        "access_token": access_token
    }

    r = requests.post(create_url, data=payload)
    creation_id = r.json()["id"]

    publish_url = f"https://graph.facebook.com/v24.0/{ig_user_id}/media_publish"

    requests.post(publish_url, data={
        "creation_id": creation_id,
        "access_token": access_token
    })
