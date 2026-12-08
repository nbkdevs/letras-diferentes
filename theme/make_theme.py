"""Builds the "Tinta Aquarela" Chrome theme (images, manifest, zip) and its store images.
Run: python3 theme/make_theme.py"""
import json, os, zipfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
T = os.path.join(HERE, "chrome")
VERSION = "1.0.0"
HOMEPAGE = "https://fontedeletra.com/letras-diferentes/"
NAME = "Tinta Aquarela"
FRAME = (27, 46, 89)
FRAME_INACTIVE = (58, 78, 118)
TAB_BG = (38, 84, 110)
TOOLBAR = (247, 241, 229)
TEXT = (27, 46, 89)
FONT = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
SERIF = "/usr/share/fonts/truetype/sand-box/google/Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)


def strip(src, w, h, base, alpha=0.18):
    """Frame strip: solid colour with a faint band of the art blended in."""
    band = src.resize((w, int(w * src.height / src.width))).crop((0, 0, w, h)).filter(ImageFilter.GaussianBlur(2))
    return Image.blend(Image.new("RGB", (w, h), base), band, alpha)


def main():
    os.makedirs(os.path.join(T, "images"), exist_ok=True)
    src = Image.open(os.path.join(HERE, "source", "tinta-aquarela.jpg")).convert("RGB")
    ntp = src.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    ntp.save(os.path.join(T, "images", "theme_ntp_background.png"), optimize=True)
    strip(src, 1920, 120, FRAME).save(os.path.join(T, "images", "theme_frame.png"))
    strip(src, 1920, 120, TAB_BG, 0.25).save(os.path.join(T, "images", "theme_tab_background.png"))
    Image.new("RGB", (1920, 120), TOOLBAR).save(os.path.join(T, "images", "theme_toolbar.png"))
    manifest = {
        "manifest_version": 3,
        "name": NAME,
        "version": VERSION,
        "description": "Indigo frame, warm paper toolbar and a teal, coral and gold watercolor ink bloom on every new tab.",
        "homepage_url": HOMEPAGE,
        "theme": {
            "images": {
                "theme_frame": "images/theme_frame.png",
                "theme_toolbar": "images/theme_toolbar.png",
                "theme_ntp_background": "images/theme_ntp_background.png",
                "theme_tab_background": "images/theme_tab_background.png",
            },
            "colors": {
                "frame": list(FRAME), "frame_inactive": list(FRAME_INACTIVE), "toolbar": list(TOOLBAR),
                "tab_text": list(TEXT), "tab_background_text": [232, 238, 248], "bookmark_text": list(TEXT),
                "ntp_background": [244, 236, 220], "ntp_text": list(TEXT), "ntp_link": [24, 110, 130],
                "ntp_header": list(FRAME), "ntp_section": list(TOOLBAR), "button_background": [24, 110, 130],
                "toolbar_button_icon": list(TEXT), "omnibox_background": [255, 252, 246], "omnibox_text": list(TEXT),
            },
            "tints": {"buttons": [0.6, 0.5, 0.3], "frame": [-1, -1, -1], "frame_inactive": [-1, -1, -1],
                      "background_tab": [-1, -1, -1]},
            "properties": {"ntp_background_alignment": "center", "ntp_background_repeat": "no-repeat",
                           "ntp_logo_alternate": 1},
        },
    }
    with open(os.path.join(T, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    dist = os.path.join(HERE, "dist")
    os.makedirs(dist, exist_ok=True)
    zp = os.path.join(dist, f"tinta-aquarela-chrome-theme-{VERSION}.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in ["manifest.json"] + [f"images/{n}" for n in sorted(os.listdir(os.path.join(T, "images")))]:
            z.write(os.path.join(T, rel), rel)
    print("theme zip", zp, os.path.getsize(zp))

    g = os.path.join(ROOT, "store-graphics")
    os.makedirs(g, exist_ok=True)
    W, H = 1280, 800
    shot = Image.new("RGB", (W, H), FRAME)
    shot.paste(strip(src, W, 44, FRAME), (0, 0))
    d = ImageDraw.Draw(shot)
    f = font(FONT, 15)
    for i, x in enumerate((18, 40, 62)):
        d.ellipse([x, 16, x + 12, 28], fill=[(240, 110, 100), (240, 190, 90), (110, 190, 120)][i])
    d.rounded_rectangle([90, 8, 330, 52], radius=10, fill=TOOLBAR)
    d.text((112, 20), "New Tab", font=f, fill=TEXT)
    d.rounded_rectangle([338, 12, 560, 44], radius=10, fill=TAB_BG)
    d.text((360, 20), "Reading list", font=f, fill=(232, 238, 248))
    d.rectangle([0, 44, W, 96], fill=TOOLBAR)
    d.rounded_rectangle([130, 54, W - 110, 86], radius=16, fill=(255, 252, 246), outline=(222, 210, 190))
    d.text((152, 61), "Search Google or type a URL", font=f, fill=(130, 120, 110))
    for x in (24, 56, 88):
        d.ellipse([x, 62, x + 14, 76], outline=TEXT, width=2)
    body = ntp.resize((W, int(W * 1080 / 1920)), Image.LANCZOS)
    shot.paste(body.crop((0, 0, W, H - 96)), (0, 96))
    sb = ImageDraw.Draw(shot, "RGBA")
    sb.rounded_rectangle([W // 2 - 290, 310, W // 2 + 290, 360], radius=25, fill=(255, 252, 246, 240),
                         outline=(222, 210, 190, 255))
    sb.text((W // 2 - 258, 325), "Search Google or type a URL", font=f, fill=(130, 120, 110))
    for i in range(6):
        x = W // 2 - 255 + i * 90
        sb.rounded_rectangle([x, 395, x + 64, 459], radius=14, fill=(255, 252, 246, 215))
        sb.ellipse([x + 20, 415, x + 44, 439], fill=[(27, 46, 89), (24, 110, 130), (226, 120, 104), (196, 160, 80),
                                                     (60, 120, 170), (120, 80, 140)][i] + (220,))
    shot.save(os.path.join(g, "cws-theme-screenshot-1280x800.png"))
    shot.resize((640, 400), Image.LANCZOS).save(os.path.join(g, "cws-theme-screenshot-640x400.png"))
    # 440x280 small promo tile
    t = src.resize((498, 280), Image.LANCZOS).crop((29, 0, 469, 280))
    td = ImageDraw.Draw(t, "RGBA")
    td.rounded_rectangle([70, 96, 370, 184], radius=18, fill=(247, 241, 229, 230))
    td.text((220, 128), NAME, font=font(SERIF, 38), fill=FRAME, anchor="mm")
    td.text((220, 164), "Chrome theme", font=font(FONT, 15), fill=(24, 110, 130), anchor="mm")
    t.save(os.path.join(g, "cws-theme-promo-440x280.png"))
    icon = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    m = Image.new("L", (128, 128), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, 127, 127], radius=26, fill=255)
    icon.paste(src.resize((228, 128), Image.LANCZOS).crop((0, 0, 128, 128)), (0, 0), m)
    icon.save(os.path.join(g, "cws-theme-icon-128.png"))
    print("store images written")


if __name__ == "__main__":
    main()
