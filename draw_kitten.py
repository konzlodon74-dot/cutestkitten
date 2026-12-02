"""Draw a kitten-in-a-teacup illustration with PIL. Output: kitten.png (1024x1024)."""
import math
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
img = Image.new("RGB", (W, H), (255, 243, 224))
d = ImageDraw.Draw(img, "RGBA")

# --- warm vertical gradient background ---
top = (255, 226, 196)
bot = (255, 248, 236)
for y in range(H):
    t = y / H
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# soft background polka dots
for (x, y, r) in [(120, 140, 26), (880, 120, 34), (790, 250, 18), (180, 300, 16),
                  (920, 420, 22), (90, 480, 20), (860, 700, 16), (140, 720, 18)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 205, 170, 90))

# table
d.ellipse([-160, 780, 1184, 1120], fill=(244, 196, 158))
d.ellipse([-160, 780, 1184, 1120], outline=(226, 172, 132), width=4)

# saucer
d.ellipse([212, 812, 812, 892], fill=(255, 255, 255), outline=(214, 180, 160), width=5)
d.ellipse([262, 828, 762, 878], outline=(232, 204, 184), width=4)

# cup handle (behind cup body)
d.arc([700, 620, 860, 800], start=270, end=90, fill=(255, 255, 255), width=42)
d.arc([700, 620, 860, 800], start=270, end=90, fill=(214, 180, 160), width=6)

# cup body
d.polygon([(252, 560), (772, 560), (712, 830), (312, 830)],
          fill=(255, 255, 255), outline=(214, 180, 160))
d.line([(252, 560), (312, 830)], fill=(214, 180, 160), width=5)
d.line([(772, 560), (712, 830)], fill=(214, 180, 160), width=5)
d.line([(312, 830), (712, 830)], fill=(214, 180, 160), width=5)

# cup decoration: hearts + stripe
d.rectangle([300, 700, 724, 730], fill=(255, 183, 197))
for hx in (380, 512, 644):
    d.ellipse([hx - 26, 628, hx - 2, 652], fill=(255, 150, 172))
    d.ellipse([hx + 2, 628, hx + 26, 652], fill=(255, 150, 172))
    d.polygon([(hx - 24, 644), (hx + 24, 644), (hx, 676)], fill=(255, 150, 172))

# tea surface
d.ellipse([252, 520, 772, 600], fill=(198, 138, 90), outline=(170, 112, 70), width=4)
d.ellipse([300, 538, 724, 586], fill=(214, 156, 106))

# steam curls, drifting up beside the ears where they stay visible
for sx in (300, 724):
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((sx + 20 * math.sin(t * 5.2), 470 - t * 150))
    d.line(pts, fill=(255, 255, 255, 190), width=10)

# --- kitten head ---
hx, hy, hr = 512, 430, 168
# ears
d.polygon([(hx - 140, hy - 90), (hx - 168, hy - 218), (hx - 52, hy - 150)],
          fill=(255, 214, 165), outline=(214, 168, 118))
d.polygon([(hx + 140, hy - 90), (hx + 168, hy - 218), (hx + 52, hy - 150)],
          fill=(255, 214, 165), outline=(214, 168, 118))
d.polygon([(hx - 126, hy - 108), (hx - 140, hy - 184), (hx - 76, hy - 142)], fill=(255, 172, 188))
d.polygon([(hx + 126, hy - 108), (hx + 140, hy - 184), (hx + 76, hy - 142)], fill=(255, 172, 188))
# face
d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(255, 226, 186), outline=(214, 168, 118), width=5)
# muzzle patch
d.ellipse([hx - 96, hy + 36, hx + 96, hy + 148], fill=(255, 246, 230))
# tabby stripes on forehead
for dx in (-52, 0, 52):
    d.line([(hx + dx, hy - 150), (hx + dx, hy - 104)], fill=(232, 176, 120), width=13)
d.line([(hx - 160, hy - 20), (hx - 118, hy - 8)], fill=(232, 176, 120), width=11)
d.line([(hx + 160, hy - 20), (hx + 118, hy - 8)], fill=(232, 176, 120), width=11)

# big glossy eyes
for ex in (hx - 68, hx + 68):
    d.ellipse([ex - 34, hy - 52, ex + 34, hy + 36], fill=(58, 40, 34))
    d.ellipse([ex - 24, hy - 40, ex + 10, hy - 6], fill=(255, 255, 255))
    d.ellipse([ex + 6, hy + 8, ex + 22, hy + 24], fill=(255, 255, 255, 200))
# upper eyelid lashes
for ex in (hx - 68, hx + 68):
    d.arc([ex - 38, hy - 60, ex + 38, hy + 30], start=180, end=330, fill=(58, 40, 34), width=7)

# blush
d.ellipse([hx - 138, hy + 44, hx - 78, hy + 78], fill=(255, 168, 182, 180))
d.ellipse([hx + 78, hy + 44, hx + 138, hy + 78], fill=(255, 168, 182, 180))

# nose + mouth
d.polygon([(hx - 16, hy + 66), (hx + 16, hy + 66), (hx, hy + 84)], fill=(255, 130, 152))
d.arc([hx - 34, hy + 74, hx, hy + 104], start=20, end=150, fill=(150, 96, 84), width=5)
d.arc([hx, hy + 74, hx + 34, hy + 104], start=30, end=160, fill=(150, 96, 84), width=5)

# whiskers
for s in (-1, 1):
    for dy, ang in ((58, -8), (74, 0), (90, 8)):
        x0, y0 = hx + s * 92, hy + dy
        x1, y1 = hx + s * 190, hy + dy + ang
        d.line([(x0, y0), (x1, y1)], fill=(200, 160, 130), width=4)

# paws hooked over the cup rim
for px in (hx - 128, hx + 128):
    d.ellipse([px - 44, 516, px + 44, 592], fill=(255, 226, 186), outline=(214, 168, 118), width=5)
    for tdx in (-18, 0, 18):
        d.line([(px + tdx, 548), (px + tdx, 568)], fill=(214, 168, 118), width=4)

# tail draped over the rim: smooth curve hanging down the cup front, tip curling up
tail = []
for i in range(61):
    t = i / 60
    x = 338 + 150 * t + 46 * math.sin(t * 2.6)
    y = 566 + 208 * math.sin(t * math.pi * 0.62) - 58 * max(0.0, t - 0.72) / 0.28
    tail.append((x, y))
d.line(tail, fill=(255, 214, 165), width=32)
for (tx, ty) in tail[::6]:
    d.ellipse([tx - 16, ty - 16, tx + 16, ty + 16], fill=(255, 214, 165))
for idx in (18, 34, 50):
    tx, ty = tail[idx]
    d.line([(tx - 13, ty), (tx + 13, ty)], fill=(232, 176, 120), width=7)

# yarn ball beside the saucer
yx, yy, yr = 858, 806, 62
d.ellipse([yx - yr, yy - yr, yx + yr, yy + yr], fill=(255, 150, 172), outline=(222, 110, 140), width=5)
for a in range(0, 180, 30):
    rad = math.radians(a)
    d.line([(yx - yr * math.cos(rad), yy - yr * math.sin(rad)),
            (yx + yr * math.cos(rad), yy + yr * math.sin(rad))], fill=(222, 110, 140), width=4)
string = [(yx - 50 - 6 * i, yy + 44 + 14 * math.sin(i / 3)) for i in range(16)]
d.line(string, fill=(222, 110, 140), width=5)

# floating hearts
for (fx, fy, s) in [(176, 210, 22), (852, 330, 18), (238, 640, 16)]:
    d.ellipse([fx - s, fy - s, fx, fy], fill=(255, 140, 166))
    d.ellipse([fx, fy - s, fx + s, fy], fill=(255, 140, 166))
    d.polygon([(fx - s, fy - 2), (fx + s, fy - 2), (fx, fy + s + 6)], fill=(255, 140, 166))

# gentle softening for a finished, storybook feel
img = img.filter(ImageFilter.GaussianBlur(radius=0.6))
img.save("kitten.png", optimize=True)
print("saved kitten.png", img.size)
