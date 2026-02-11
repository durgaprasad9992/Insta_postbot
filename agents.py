import time
from core.quote_engine import generate_quote
from core.caption_engine import generate_caption
from media.image_engine import create_quote_image
from api.imgbb_api import upload_imgbb
from api.instagram_api import post_instagram
from utils.logger import log


POST_INTERVAL = 60 * 60 * 3  # 3 hours


def run_cycle():
    try:
        log("Starting new cycle...")

        quote = generate_quote()
        caption = generate_caption(quote)

        image_path = create_quote_image(quote)
        image_url = upload_imgbb(image_path)

        post_instagram(image_url, caption)

        log("Cycle completed successfully.")

    except Exception as e:
        log(f"Cycle failed: {str(e)}")


def run_bot():
    log("🚀 V12 Instagram AI Bot Started")

    while True:
        run_cycle()
        time.sleep(POST_INTERVAL)
