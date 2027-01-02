"""The two pictures, into a folder called pictures. Microwave shades: V minus H at 89 GHz, with everything wider than 400 km taken away."""
import warnings
from common import *
from PIL import ImageDraw, ImageFont
from scipy.ndimage import label
warnings.filterwarnings("ignore")
OUT = os.path.join(HERE, "pictures")
os.makedirs(OUT, exist_ok=True)
HALF, CX, CY = 520, -40, -60            # half the width in km, and the middle on our map
SEA = (18, 32, 46)


def places(px):
    g = (np.arange(px) + .5) / px * 2 * HALF - HALF
    return np.meshgrid(CX + g, CY - g)


def glow(day, px):
    """Grey: bright where V is far above H. Dark blue: open sea and its loose edge."""
    a = amsr2(day)
    wet = gaussian_filter(np.nan_to_num(a, nan=40.), .8) > 27
    l, _ = label(wet)
    sea = np.isin(l, [i for i in range(1, l.max() + 1) if (l == i).sum() > 400])     # small gaps inside the ice stay as they are
    h = a - smooth(np.where(wet, np.nan, a), 400 / 2.355, 6.25)
    fill = smooth(np.where(wet, np.nan, a), 400 / 2.355, 6.25)
    near = gaussian_filter(np.where(np.isfinite(fill), fill, 0), 20) / np.maximum(gaussian_filter(np.isfinite(fill).astype(float), 20), 1e-3)
    h = np.where(np.isfinite(h), h, a - near)
    x, y = places(px)
    v = gaussian_filter(to_map(np.clip(np.nan_to_num(h), -15, 15), x, y, 3), px / 780 * 1.3)
    m = to_map(sea.astype(float), x, y) > .5
    c = np.dstack([np.clip((v + 5) / 11.5, 0, 1) * 255] * 3)
    c[m] = SEA
    return Image.fromarray(c.astype("uint8"))


def moon(day, px, sat="NOAA20"):
    """Moonlight picture. Light and dark are evened out over about 100 km, or the white ice would hide the clouds' shapes."""
    a = np.array(Image.open(gibs(f"VIIRS_{sat}_DayNightBand", day, 1050)).convert("L")).astype(float)
    v = to_map(a, *places(px))
    q = v - gaussian_filter(v, px / 16)
    return Image.fromarray(np.clip(135 + 42 * q / np.maximum(np.sqrt(gaussian_filter(q ** 2, px / 8)), 2.5), 0, 255).astype("uint8")).convert("RGB")


def font(s):
    return ImageFont.load_default(size=s)


def save(im, name, limit=150_000):
    for q in range(88, 30, -3):
        im.save(os.path.join(OUT, name), quality=q, method=6)
        if os.path.getsize(os.path.join(OUT, name)) < limit:
            break
    print(name, im.size, os.path.getsize(os.path.join(OUT, name)) // 1000, "KB")


def before_and_after(px=470, gap=8, top=34):
    days = (("2024-07-21", "21 July: before"), ("2024-07-24", "24 July: the storm"), ("2024-07-26", "26 July: after"))
    W, H = px * 3 + gap * 2, (px + top) * 2 + 40
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    for i, (day, text) in enumerate(days):
        x = i * (px + gap)
        d.text((x + 2, 6), text + ", by moonlight", fill="black", font=font(20))
        im.paste(moon(day, px), (x, top))
        d.text((x + 2, top + px + 6), "Same place, microwave map", fill="black", font=font(20))
        im.paste(glow(day, px), (x, top * 2 + px))
    y = H - 20
    km = px / (2 * HALF)
    d.line((4, y, 4 + 300 * km, y), fill="black", width=4)
    d.text((14 + 300 * km, y - 13), "300 km", fill="black", font=font(20))
    d.text((W - 250, y - 13), "North is up at the middle", fill="black", font=font(20))
    save(im, "before-and-after.webp")


if __name__ == "__main__":
    save(glow("2024-07-26", 1000), "rings.webp")
    before_and_after()
