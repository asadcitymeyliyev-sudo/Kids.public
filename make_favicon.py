from PIL import Image, ImageDraw, ImageFont
import os

sizes = [(512, "favicon.png"), (64, "favicon-64.png"), (32, "favicon-32.png"), (16, "favicon-16.png")]
text = "K🎓"
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

os.makedirs("public", exist_ok=True)

for size, filename in sizes:
    img = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype(font_path, int(size/2))
    except:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0,0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text(((size - w)/2, (size - h)/2), text, font=font, fill=(0,0,0,255))
    img.save(f"public/{filename}")
    print(f"{filename} создан!")
