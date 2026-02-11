from PIL import Image, ImageDraw, ImageFont
import textwrap
from core.color_engine import get_palette


def create_quote_image(quote, filename="quote.jpg"):
    width, height = 1080, 1080
    palette = get_palette()

    img = Image.new("RGB", (width, height), palette[0])
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 60)
    except:
        font = ImageFont.load_default()

    wrapped = textwrap.fill(quote, width=25)

    bbox = draw.multiline_textbbox((0, 0), wrapped, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    x = (width - text_w) / 2
    y = (height - text_h) / 2

    draw.multiline_text((x, y), wrapped, fill="white", font=font, align="center")

    img.save(filename)
    return filename
