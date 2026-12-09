from pathlib import Path

from PIL import Image

src_dir = Path(r"D:\Elvis - Fox Team\WhatsApp Unknown 2026-12-09 at 14.07.07")
pub = Path(r"D:\Elvis - Fox Team\public")
img_dir = pub / "images"
img_dir.mkdir(parents=True, exist_ok=True)


def open_rgb(name):
    return Image.open(src_dir / name).convert("RGB")


def save_webp(im, path, quality=78):
    im.save(path, "WEBP", quality=quality, method=6)
    print(f"{path.name}\t{im.size[0]}x{im.size[1]}\t{path.stat().st_size}")


def long_edge(im, edge):
    w, h = im.size
    scale = edge / max(w, h)
    if scale >= 1:
        return im
    return im.resize((round(w * scale), round(h * scale)), Image.Resampling.LANCZOS)


jobs = {
    "arch-before.webp": ("WhatsApp Image 2026-12-09 at 13.36.27.jpeg", 1400, 76),
    "arch-after.webp": ("WhatsApp Image 2026-12-09 at 13.36.27 (1).jpeg", 1400, 76),
    "handle-before.webp": ("WhatsApp Image 2026-12-09 at 13.36.27 (2).jpeg", 1600, 80),
    "handle-after.webp": ("WhatsApp Image 2026-12-09 at 13.36.27 (3).jpeg", 1400, 76),
    "line-before.webp": ("WhatsApp Image 2026-12-09 at 13.36.28 (5).jpeg", 1400, 76),
    "line-after.webp": ("WhatsApp Image 2026-12-09 at 13.36.28 (6).jpeg", 1400, 76),
}

for out_name, (src_name, edge, quality) in jobs.items():
    save_webp(long_edge(open_rgb(src_name), edge), img_dir / out_name, quality)

door_box = (0, 220, 1080, 1120)
for out_name, src_name in (
    ("door-before.webp", "WhatsApp Image 2026-12-09 at 13.36.27 (4).jpeg"),
    ("door-after.webp", "WhatsApp Image 2026-12-09 at 13.36.28.jpeg"),
):
    cropped = open_rgb(src_name).crop(door_box)
    save_webp(long_edge(cropped, 1400), img_dir / out_name, 80)

hero = open_rgb("WhatsApp Image 2026-12-09 at 13.36.27 (2).jpeg")
width, height = hero.size
og_height = round(width * 630 / 1200)
top = max(0, (height - og_height) // 2 - 40)
og = hero.crop((0, top, width, top + og_height)).resize((1200, 630), Image.Resampling.LANCZOS)
og_path = img_dir / "og.jpg"
og.save(og_path, "JPEG", quality=82, optimize=True)
print(f"og.jpg\t1200x630\t{og_path.stat().st_size}")


def knock(im, mode):
    im = im.convert("RGBA")
    pixels = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, _ = pixels[x, y]
            if mode == "dark":
                neutral = abs(r - g) < 18 and abs(g - b) < 18 and r < 90
                lum = (r + g + b) / 3
                if neutral and lum <= 26:
                    pixels[x, y] = (0, 0, 0, 0)
                elif neutral and lum < 48:
                    pixels[x, y] = (r, g, b, int(255 * (lum - 26) / 22))
            else:
                lum = min(r, g, b)
                if r > 246 and g > 246 and b > 246:
                    pixels[x, y] = (255, 255, 255, 0)
                elif lum > 232 and abs(r - g) < 8 and abs(g - b) < 8:
                    t = max(0, min(1, (246 - lum) / 14))
                    pixels[x, y] = (r, g, b, int(255 * t))
    return im


def trim(im, pad=8):
    bbox = im.getchannel("A").getbbox()
    if not bbox:
        return im
    left, top, right, bottom = bbox
    return im.crop(
        (
            max(0, left - pad),
            max(0, top - pad),
            min(im.width, right + pad),
            min(im.height, bottom + pad),
        )
    )


def scale_w(im, width):
    height = round(im.height * width / im.width)
    return im.resize((width, height), Image.Resampling.LANCZOS)


dark = trim(knock(Image.open(src_dir / "WhatsApp Image 2026-12-09 at 13.36.28 (3).jpeg"), "dark"), 12)
light = trim(knock(Image.open(src_dir / "WhatsApp Image 2026-12-09 at 13.36.28 (4).jpeg"), "light"), 12)
badge = trim(knock(Image.open(src_dir / "WhatsApp Image 2026-12-09 at 13.36.28 (1).jpeg"), "dark"), 4)

dark_out = scale_w(dark, 720)
light_out = scale_w(light, 720)
badge_out = scale_w(badge, 512)
dark_out.save(img_dir / "logo-on-dark.webp", "WEBP", quality=90, method=6)
light_out.save(img_dir / "logo-on-light.webp", "WEBP", quality=90, method=6)
badge_out.save(img_dir / "badge.webp", "WEBP", quality=90, method=6)
print("logo-on-dark", dark_out.size, (img_dir / "logo-on-dark.webp").stat().st_size)
print("logo-on-light", light_out.size, (img_dir / "logo-on-light.webp").stat().st_size)
print("badge", badge_out.size)

ORANGE = (240, 80, 16)


def is_orange(r, g, b):
    return r > 150 and r > g + 25 and g < 170 and b < 120


def clean_dark(im):
    im = im.convert("RGBA")
    pixels = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = pixels[x, y]
            if a < 16:
                pixels[x, y] = (0, 0, 0, 0)
                continue
            if is_orange(r, g, b):
                pixels[x, y] = (*ORANGE, 255 if a > 90 else a)
            elif r > 165 and g > 165 and b > 165:
                pixels[x, y] = (255, 255, 255, 255 if a > 90 else a)
            else:
                lum = (r + g + b) / 3
                if lum > 110:
                    pixels[x, y] = (255, 255, 255, min(255, int(a * lum / 220)))
                else:
                    pixels[x, y] = (0, 0, 0, 0)
    return trim(im, 8)


def clean_light(im):
    im = im.convert("RGBA")
    pixels = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = pixels[x, y]
            if a < 16:
                pixels[x, y] = (0, 0, 0, 0)
                continue
            if is_orange(r, g, b):
                pixels[x, y] = (*ORANGE, 255 if a > 90 else a)
            elif r < 55 and g < 55 and b < 55:
                pixels[x, y] = (12, 14, 16, 255 if a > 90 else a)
            elif abs(r - g) < 16 and abs(g - b) < 16 and 70 < r < 190:
                pixels[x, y] = (108, 114, 122, 255 if a > 90 else a)
            elif r > 230 and g > 230 and b > 230:
                pixels[x, y] = (0, 0, 0, 0)
            else:
                pixels[x, y] = (0, 0, 0, 0)
    return trim(im, 8)


dark_out = scale_w(clean_dark(dark_out), 720)
light_out = scale_w(clean_light(light_out), 720)
dark_out.save(img_dir / "logo-on-dark.webp", "WEBP", quality=90, method=6)
light_out.save(img_dir / "logo-on-light.webp", "WEBP", quality=90, method=6)
print("logo-on-dark", dark_out.size, (img_dir / "logo-on-dark.webp").stat().st_size)
print("logo-on-light", light_out.size, (img_dir / "logo-on-light.webp").stat().st_size)


def orange_fox(im):
    im = im.copy()
    pixels = im.load()
    start = None
    for y in range(im.height):
        for x in range(int(im.width * 0.4)):
            r, g, b, a = pixels[x, y]
            if a > 140 and is_orange(r, g, b):
                start = (x, y)
                break
        if start:
            break
    seen = {start}
    queue = [start]
    while queue:
        x, y = queue.pop()
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if (
                0 <= nx < im.width
                and 0 <= ny < im.height
                and (nx, ny) not in seen
            ):
                r, g, b, a = pixels[nx, ny]
                if a > 140 and is_orange(r, g, b):
                    seen.add((nx, ny))
                    queue.append((nx, ny))
    for y in range(im.height):
        for x in range(im.width):
            if (x, y) not in seen:
                pixels[x, y] = (0, 0, 0, 0)
    return trim(im, 4)


fox = orange_fox(dark_out)
fox_512 = scale_w(fox, 512)
fox_512.save(img_dir / "fox-mark.webp", "WEBP", quality=90, method=6)
print("fox", fox_512.size)


def favicon_canvas(mark, size, bg=None):
    canvas = Image.new("RGBA", (size, size), bg if bg else (0, 0, 0, 0))
    scaled = mark.copy()
    scaled.thumbnail((int(size * 0.86), int(size * 0.86)), Image.Resampling.LANCZOS)
    canvas.paste(scaled, ((size - scaled.width) // 2, (size - scaled.height) // 2), scaled)
    return canvas


head = fox.crop((0, 0, fox.width, int(fox.height * 0.62)))
favicon_canvas(head, 32).save(pub / "favicon-32.png")
favicon_48 = favicon_canvas(head, 48)
favicon_48.save(pub / "favicon-48.png")
favicon_canvas(badge, 180, (11, 13, 16, 255)).save(pub / "apple-touch-icon.png")
favicon_48.save(pub / "favicon.ico", sizes=[(48, 48)])
print("favicons written")
