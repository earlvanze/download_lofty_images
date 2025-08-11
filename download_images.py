# requirements: pip install pillow requests
import os, io, zipfile, time, requests
from PIL import Image

URLS = [
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HFGWEAJDQKZMQGTH2.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2JMN1PYPSAWCMB8KSD.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HRHX6B8SXNYVSZ8GW.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2JKX80MHBYAD4QV5S4.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H6JKBS5TXDZGF51P5.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H9XP3EEWAAPTY0F74.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H2MA6GNYJ1GHAR6F6.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H2SG9088DTZNT64N3.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HW16PSD29SFC1XYQY.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HRSHXY21AGZM1MSYJ.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HP5QGGW9B0YEGVXVJ.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H44QPQRBXWNBN42F0.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2JDQ3QMJJHGVCZTJ82.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HECA76YJ9N4X3RBKV.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2J1KWMV6GHRJJH12HT.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2JCKR3K2M5DFZFM5K1.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H0N6CW3AAVFG5NJ0J.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H7VQ4C3P1BT5AC09J.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H2NWMFJWARGZWSA2G.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HBBR4X31MQ1Z9H7B0.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2JSPRG9ERHF1F2B0AX.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HF0DAT3V36KV1GABF.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H6MH5BYZ9CH9ENXWR.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2H2RZ4W7NT9DRSXV1N.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HSXQEH18GY5BFQXCP.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HPAF0QEZQ5DN9VWE7.webp",
    "https://images.lofty.ai/images/01G2XA6K4VX3F38FXD2NXZJ83B/01HFFQ6E2HF31691KVF94VN3M1.webp",
]

OUT_DIR = "lofty_jpgs"
ZIP_NAME = "lofty_images_jpg.zip"
os.makedirs(OUT_DIR, exist_ok=True)

def fetch(url, retries=3, timeout=30):
    for i in range(retries):
        try:
            r = requests.get(url, timeout=timeout)
            r.raise_for_status()
            return r.content
        except Exception as e:
            if i == retries - 1:
                print(f"[ERROR] {url} -> {e}")
                return None
            time.sleep(1.5 * (i+1))

def webp_to_jpg_bytes(webp_bytes):
    with Image.open(io.BytesIO(webp_bytes)) as im:
        # Ensure RGB (handle transparency by compositing on white)
        if im.mode in ("RGBA", "LA"):
            bg = Image.new("RGB", im.size, (255, 255, 255))
            bg.paste(im.convert("RGBA"), mask=im.getchannel("A"))
            im = bg
        else:
            im = im.convert("RGB")
        out = io.BytesIO()
        im.save(out, format="JPEG", quality=90, optimize=True, progressive=True)
        return out.getvalue()

saved = []
for url in dict.fromkeys(URLS):  # dedup preserving order
    name = url.split("/")[-1].rsplit(".", 1)[0] + ".jpg"
    data = fetch(url)
    if not data:
        continue
    jpg = webp_to_jpg_bytes(data)
    path = os.path.join(OUT_DIR, name)
    with open(path, "wb") as f:
        f.write(jpg)
    saved.append(path)
    print(f"Saved {name}")

with zipfile.ZipFile(ZIP_NAME, "w", compression=zipfile.ZIP_DEFLATED) as z:
    for p in saved:
        z.write(p, os.path.basename(p))

print(f"\n✅ Converted {len(saved)} images to JPG and zipped -> {ZIP_NAME}")
