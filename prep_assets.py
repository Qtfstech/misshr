import pymupdf, os, io
from PIL import Image, ImageOps

pdf = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = pymupdf.open(pdf)
base_out = r"D:\Downloads\missmrHr\contest\assets"
os.makedirs(base_out, exist_ok=True)

def rgba(xref):
    info = doc.extract_image(xref)
    im = Image.open(io.BytesIO(info["image"])).convert("RGB")
    if info.get("smask"):
        m = doc.extract_image(info["smask"])
        mask = Image.open(io.BytesIO(m["image"])).convert("L")
        if mask.size != im.size:
            mask = mask.resize(im.size, Image.LANCZOS)
        im = im.convert("RGBA")
        im.putalpha(mask)
    else:
        im = im.convert("RGBA")
    return im

def trim(im, pad=6):
    a = im.getchannel("A")
    bbox = a.getbbox()
    if bbox:
        x0,y0,x1,y1 = bbox
        x0=max(0,x0-pad); y0=max(0,y0-pad); x1=min(im.width,x1+pad); y1=min(im.height,y1+pad)
        im = im.crop((x0,y0,x1,y1))
    return im

def save(im, name, maxw=None, fmt="WEBP", q=90):
    if maxw and im.width > maxw:
        im = im.resize((maxw, round(im.height*maxw/im.width)), Image.LANCZOS)
    path = os.path.join(base_out, name)
    if fmt == "WEBP":
        im.save(path, "WEBP", quality=q, method=6)
    else:
        im.save(path, fmt, quality=q)
    print(name, im.size, round(os.path.getsize(path)/1024), "KB")

logo = trim(rgba(852), 2); save(logo, "logo.webp", 440)
save(logo, "favicon.png", 64, "PNG")

mr = trim(rgba(872), 4); save(mr, "mr.webp", 900)
ms = trim(rgba(873), 4); save(ms, "ms.webp", 900)

podium = trim(rgba(881), 2); save(podium, "podium.webp", 1600)
crown = trim(rgba(1293), 2); save(crown, "crown.webp", 640)

plaque = trim(rgba(874), 2); save(plaque, "hero-plaque.webp", 1400)
ribbon = trim(rgba(877), 2); save(ribbon, "ribbon.webp", 700)
ribbon2 = ribbon.transpose(Image.FLIP_LEFT_RIGHT); save(ribbon2, "ribbon-left.webp", 700)

# city strips
for xref, name in [(1018,"journey-hyderabad.webp"), (1021,"journey-goa.webp"), (1026,"journey-goa2.webp"), (1029,"journey-goa-sunset.webp")]:
    im = rgba(xref)
    # strip has cream fade on left, keep it as image card background
    save(im, name, 1044, "WEBP", 88)

# skyline crop
bg = Image.open(io.BytesIO(doc.extract_image(868)["image"])).convert("RGB")
sky = bg.crop((0, 520, bg.width, 905))
sky.save(os.path.join(base_out, "skyline.webp"), "WEBP", quality=86)
print("skyline", sky.size)

# OG image from page 1 render
page = doc[0]
pix = page.get_pixmap(dpi=150)
im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
target = (1200, 630)
scale = max(target[0]/im.width, target[1]/im.height)
im2 = im.resize((round(im.width*scale), round(im.height*scale)), Image.LANCZOS)
left = (im2.width-target[0])//2
top = int((im2.height-target[1])*0.35)
im2.crop((left, top, left+target[0], top+target[1])).save(os.path.join(base_out, "og-image.jpg"), "JPEG", quality=88)
print("og-image", target)
