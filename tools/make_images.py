"""Makes the header logo, browser icons and the link-preview image from images/logo.png.
Run from the repo folder after replacing images/logo.png:  python3 tools/make_images.py
Needs Pillow (pip install pillow)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops
import os

GREEN, GOLD, WHITE = (11, 93, 54), (253, 185, 19), (255, 255, 255)
src = Image.open('images/logo.png').convert('RGB')

def trim(im, pad=0):
    """Crop away the white border."""
    bg = Image.new('RGB', im.size, WHITE)
    box = ImageChops.difference(im, bg).convert('L').point(lambda p: 255 if p > 24 else 0).getbbox()
    box = (max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.width), min(box[3] + pad, im.height))
    return im.crop(box)

logo = trim(src, 4)

# 1. Header logo: 3x the 90x60 display size, palette PNG to keep it small
h = logo.resize((270, round(270 * logo.height / logo.width)), Image.LANCZOS)
h.quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save('images/logo-header.png', optimize=True)

# 2. Icons: the building-and-excavator mark (top part of the logo, above the word MILABI), on a square
mark = trim(logo.crop((0, 0, logo.width, int(logo.height * 0.52))), 2)
side = int(max(mark.size) * 1.12)
sq = Image.new('RGB', (side, side), WHITE)
sq.paste(mark, ((side - mark.width) // 2, (side - mark.height) // 2))
sq.resize((180, 180), Image.LANCZOS).save('images/apple-touch-icon.png', optimize=True)
sq.resize((32, 32), Image.LANCZOS).save('images/favicon-32.png', optimize=True)
sq.resize((512, 512), Image.LANCZOS).save('images/icon-512.png', optimize=True)

# 3. Link preview for WhatsApp, Telegram, Facebook: 1200x630
og = Image.new('RGB', (1200, 630), WHITE)
lw = 560
l = logo.resize((lw, round(lw * logo.height / logo.width)), Image.LANCZOS)
og.paste(l, ((1200 - lw) // 2, 70))
d = ImageDraw.Draw(og)
d.rectangle([0, 600, 1200, 630], fill=GOLD)
d.rectangle([0, 470, 1200, 600], fill=GREEN)
font = None
for f in ['/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/Library/Fonts/Arial Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
    if os.path.exists(f):
        font = ImageFont.truetype(f, 40); break
text = 'Machinery rental with expert operators · Ethiopia'
if font:
    w = d.textlength(text, font=font)
    d.text(((1200 - w) / 2, 512), text, fill=WHITE, font=font)
og.save('images/og-image.jpg', quality=86, optimize=True, progressive=True)

for f in ['logo-header.png', 'apple-touch-icon.png', 'favicon-32.png', 'icon-512.png', 'og-image.jpg']:
    print(f'{f:22} {os.path.getsize("images/" + f) // 1024} KB')
