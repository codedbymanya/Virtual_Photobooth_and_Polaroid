from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

def create_polaroid(photo_path, output_path):
    photo = Image.open(photo_path).convert("RGB")

    # Polaroid dimensions
    width = 600
    height = 700

    # Create white Polaroid background
    polaroid = Image.new("RGB", (width, height), "white")

    # Resize photo to fit inside the frame
    photo_width = 540
    photo_height = 540

    photo.thumbnail((photo_width, photo_height))

    # Center photo horizontally
    x = (width - photo.width) // 2
    y = 40

    polaroid.paste(photo, (x, y))

    # Add date at the bottom
    draw = ImageDraw.Draw(polaroid)
    font = ImageFont.truetype("arial.ttf", 32)
    date_text = datetime.now().strftime("%d %b %Y")

    draw.text(
        (width // 2, 625),
        date_text,
        fill="black",
        font= font,
        anchor="mm"
    )

    polaroid.save(output_path)

    return output_path
