"""Draws assets/roadmap.png, the capstone path shown on the profile README, and the card of the capstone being built
until it has a photo (assets/cards/air-ring.jpg).

Edit STAGES (status: done | now | next) and run:  python3 assets/src/roadmap.py
Needs Pillow and the macOS system font Avenir Next.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

STAGES = [
    ("Arduino Starter Kit", "arduino", "done", ["Electronics, PWM, ADC,", "interrupts, sensors"]),
    ("Spider-Bot replica", "spider", "done", ["CAD and 3D printing,", "linkages, motors, batteries"]),
    ("Air Ring", "ring", "now", ["Body sensors, machine", "learning, teleoperation"]),
    ("Quadruped", "quadruped", "next", ["ROS 2, MuJoCo, RL,", "sim-to-real, VLM planning"]),
    ("Humanoid", "humanoid", "next", ["RL in simulation,", "robot foundation models"]),
]

W, H, S = 1400, 540, 4  # logical size, supersampling (saved at 2x for retina)
BG, GRID = (24, 25, 28), (36, 38, 42)
WHITE, GREY, DIM = (236, 238, 240), (150, 156, 164), (92, 98, 106)
STATUS = {
    "done": ((45, 164, 78), "DONE"),
    "now": ((251, 133, 0), "BUILDING NOW"),
    "next": ((110, 116, 124), "NEXT"),
}
OUT = Path(__file__).resolve().parents[1] / "roadmap.png"
AV = "/System/Library/Fonts/Avenir Next.ttc"


def font(size, face):  # faces: 0 Bold, 2 Demi Bold, 5 Medium, 7 Regular
    return ImageFont.truetype(AV, size * S, index=face)


img = Image.new("RGB", (W * S, H * S), BG)
d = ImageDraw.Draw(img)


def P(*xy):
    return [v * S for v in xy]


def line(pts, col, w=4):
    d.line([v * S for p in pts for v in p], fill=col, width=w * S, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = w / 2
        d.ellipse(P(x - r, y - r, x + r, y + r), fill=col)


def joint(x, y, col, r=4.5):
    d.ellipse(P(x - r, y - r, x + r, y + r), fill=BG, outline=col, width=int(2.5 * S))


def rect(x0, y0, x1, y1, col, w=4, r=6, fill=None):
    d.rounded_rectangle(P(x0, y0, x1, y1), radius=r * S, outline=col, width=w * S, fill=fill)


def text(x, y, s, f, col, anchor="mm", spacing=0):
    if not spacing:
        d.text((x * S, y * S), s, font=f, fill=col, anchor=anchor)
        return
    widths = [f.getlength(c) + spacing * S for c in s]
    cx = x * S - (sum(widths) - spacing * S) / 2
    for c, wd in zip(s, widths):
        d.text((cx, y * S), c, font=f, fill=col, anchor="lm")
        cx += wd


# Icons, drawn around (cx, cy) inside a ~130 px box, line art with joint dots like the logo.
def arduino(cx, cy, c):
    rect(cx - 56, cy - 38, cx + 56, cy + 38, c, r=8)
    for i in range(8):
        x = cx - 40 + i * 11
        d.rectangle(P(x - 3, cy - 30, x + 3, cy - 24), fill=c)
        d.rectangle(P(x - 3, cy + 24, x + 3, cy + 30), fill=c)
    rect(cx - 14, cy - 12, cx + 22, cy + 12, c, w=3, r=2)
    rect(cx - 66, cy - 16, cx - 46, cy + 6, c, w=3, r=2)  # USB
    joint(cx - 38, cy + 6, c, 4)


def spider(cx, cy, c):
    for side in (-1, 1):
        for k, (dy, reach, drop) in enumerate([(-14, 56, -18), (-4, 64, 4), (6, 62, 24), (16, 50, 40)]):
            hip = (cx + side * 22, cy + dy)
            knee = (cx + side * reach * 0.72, cy + dy - 26 + k * 4)
            foot = (cx + side * reach, cy + drop + 18)
            line([hip, knee, foot], c, 3)
    d.ellipse(P(cx - 28, cy - 24, cx + 28, cy + 26), fill=BG, outline=c, width=4 * S)
    for ex in (-11, 11):
        d.ellipse(P(cx + ex - 7, cy - 10, cx + ex + 7, cy + 4), outline=c, width=3 * S)
        d.ellipse(P(cx + ex - 2, cy - 5, cx + ex + 2, cy - 1), fill=c)


def ring(cx, cy, c):  # an open hand and its forearm, with the ring round it
    for side in (-1, 1):
        line([(cx + side * 15, cy + 2), (cx + side * 21, cy + 58)], c, 4)  # forearm
    for dx, top in ((-15, -46), (-5, -56), (5, -53), (15, -42)):  # fingers
        line([(cx + dx, cy - 22), (cx + dx * 1.25, cy + top)], c, 6)
    line([(cx + 17, cy - 6), (cx + 34, cy - 26)], c, 6)  # thumb
    rect(cx - 20, cy - 26, cx + 20, cy + 4, c, r=8, fill=BG)  # palm
    rect(cx - 32, cy + 22, cx + 32, cy + 42, c, r=8, fill=BG)  # the ring and its sensors
    for dx in (-18, 0, 18):
        joint(cx + dx, cy + 32, c, 4)


def quadruped(cx, cy, c):
    far = tuple(int(BG[j] * 0.45 + c[j] * 0.55) for j in range(3))
    for col, dx in ((far, 9), (c, 0)):  # far legs a step behind, near legs in front
        for hx in (cx - 36 + dx, cx + 22 + dx):
            hip, knee, foot = (hx, cy - 6), (hx - 13, cy + 18), (hx - 2, cy + 42)
            line([hip, knee, foot], col, 4)
            joint(*knee, col)
            joint(*hip, col)
    rect(cx - 50, cy - 28, cx + 38, cy - 6, c, r=6, fill=BG)
    rect(cx + 38, cy - 34, cx + 60, cy - 14, c, w=3, r=4, fill=BG)  # head
    joint(cx - 36, cy - 6, c)
    joint(cx + 22, cy - 6, c)


def humanoid(cx, cy, c):
    d.ellipse(P(cx - 11, cy - 58, cx + 11, cy - 36), outline=c, width=4 * S)
    rect(cx - 20, cy - 30, cx + 20, cy + 8, c, r=5)
    for side in (-1, 1):
        sh, el, ha = (cx + side * 24, cy - 26), (cx + side * 34, cy - 2), (cx + side * 32, cy + 22)
        line([sh, el, ha], c, 4)
        hip, kn, ft = (cx + side * 10, cy + 12), (cx + side * 13, cy + 36), (cx + side * 11, cy + 58)
        line([hip, kn, ft], c, 4)
        line([ft, (ft[0] + side * 9, ft[1])], c, 4)
        for j in (sh, el, kn):
            joint(*j, c)


ICONS = {"arduino": arduino, "spider": spider, "ring": ring, "quadruped": quadruped, "humanoid": humanoid}

# Blueprint grid
for x in range(0, W, 40):
    d.line(P(x, 0, x, H), fill=GRID, width=S)
for y in range(0, H, 40):
    d.line(P(0, y, W, y), fill=GRID, width=S)

text(W / 2, 46, "ONE ROBOT AT A TIME", font(17, 5), GREY, spacing=7)
d.line(P(W / 2 - 150, 68, W / 2 + 150, 68), fill=DIM, width=S)

col_w = W / len(STAGES)
xs = [col_w * (i + 0.5) for i in range(len(STAGES))]
TY, R = 200, 86

for i, (name, icon, st, learn) in enumerate(STAGES):
    cx = xs[i]
    col, label = STATUS[st]
    ink = WHITE if st != "next" else GREY
    if st == "now":  # glow ring
        for k in range(10, 0, -1):
            a = 0.05 * (11 - k) / 10
            glow = tuple(int(BG[j] * (1 - a) + col[j] * a) for j in range(3))
            d.ellipse(P(cx - R - k * 2.2, TY - R - k * 2.2, cx + R + k * 2.2, TY + R + k * 2.2), fill=glow)
    d.ellipse(P(cx - R, TY - R, cx + R, TY + R), fill=BG, outline=col, width=(5 if st != "next" else 3) * S)
    ICONS[icon](cx, TY + 4, ink)

    text(cx, 320, f"CAPSTONE {i}", font(16, 5), GREY, spacing=4)
    text(cx, 352, name, font(28, 2), ink)
    # status chip
    f = font(14, 0)
    tw = sum(f.getlength(ch) + 2.5 * S for ch in label) / S
    cw = tw + 30
    if st == "next":
        rect(cx - cw / 2, 380, cx + cw / 2, 410, DIM, w=2, r=15)
        text(cx, 395.5, label, f, GREY, spacing=2.5)
    else:
        d.rounded_rectangle(P(cx - cw / 2, 380, cx + cw / 2, 410), radius=15 * S, fill=col)
        text(cx, 395.5, label, f, (255, 255, 255), spacing=2.5)
    for k, ln in enumerate(learn):
        text(cx, 450 + k * 30, ln, font(21, 7), GREY if st != "next" else (122, 128, 136))

# Track between nodes: solid in the colour of the stage it leaves if that stage is done, dashed otherwise
for i in range(len(STAGES) - 1):
    x0, x1 = xs[i] + R + 10, xs[i + 1] - R - 10
    st = STAGES[i][2]
    if st == "done":
        d.line(P(x0, TY, x1, TY), fill=STATUS["done"][0], width=4 * S)
    else:
        x = x0
        while x < x1:
            d.line(P(x, TY, min(x + 12, x1), TY), fill=DIM, width=3 * S)
            x += 22
    d.polygon(P(x1 - 2, TY - 8, x1 + 8, TY, x1 - 2, TY + 8), fill=STATUS["done"][0] if st == "done" else DIM)

img.resize((W * 2, H * 2), Image.LANCZOS).save(OUT, optimize=True)
print(OUT)

# The card: the icon alone, in its «building now» circle, on the same grid
img = Image.new("RGB", (270 * S, 169 * S), BG)
d = ImageDraw.Draw(img)
for x in range(15, 270, 20):
    d.line(P(x, 0, x, 169), fill=GRID, width=S // 2)
for y in range(4, 169, 20):
    d.line(P(0, y, 270, y), fill=GRID, width=S // 2)
d.ellipse(P(135 - 74, 84 - 74, 135 + 74, 84 + 74), fill=BG, outline=STATUS["now"][0], width=4 * S)
ring(135, 86, WHITE)
CARD = OUT.parent / "cards" / "air-ring.jpg"
img.resize((800, 500), Image.LANCZOS).save(CARD, quality=90)
print(CARD)
