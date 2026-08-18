# scripts/make_icon.py
# Create a simple calculator-style icon and save as assets\calculator.ico
from PIL import Image, ImageDraw
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'assets')
OUT_DIR = os.path.normpath(OUT_DIR)
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, 'calculator.ico')

size = 256
img = Image.new('RGBA', (size, size), (50, 115, 220, 255))  # blue background
draw = ImageDraw.Draw(img)

# screen
draw.rounded_rectangle([20, 18, size-20, 100], radius=10, fill=(240, 240, 245, 255))

# keypad: draw rows of rounded buttons
btn_w, btn_h = 40, 30
start_x = 32
start_y = 120
gap_x = 18
gap_y = 18
cols = 4
rows = 3
for r in range(rows):
    for c in range(cols):
        x = start_x + c * (btn_w + gap_x)
        y = start_y + r * (btn_h + gap_y)
        draw.rounded_rectangle([x, y, x+btn_w, y+btn_h], radius=6, fill=(250,250,250,255))

# large zero button
draw.rounded_rectangle([32, start_y + 3*(btn_h+gap_y), 32 + (btn_w*2 + gap_x), start_y + 3*(btn_h+gap_y) + btn_h], radius=6, fill=(250,250,250,255))

# plus button on the right
draw.rounded_rectangle([size - 32 - btn_w, start_y + btn_h, size - 32, start_y + btn_h + btn_h*2 + gap_y], radius=6, fill=(255, 215, 0, 255))

# Optionally draw a small plus sign on the yellow button
px = size - 32 - btn_w//2
py = start_y + btn_h + btn_h
draw.line([px-8, py, px+8, py], fill=(0,0,0,255), width=3)
draw.line([px, py-8, px, py+8], fill=(0,0,0,255), width=3)

# save as ICO with multiple sizes
icon_sizes = [(256,256),(128,128),(64,64),(48,48),(32,32),(16,16)]
img.save(OUT_PATH, sizes=icon_sizes)
print(f"Wrote icon to {OUT_PATH}")
