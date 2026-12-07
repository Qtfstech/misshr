import pymupdf, io, os
from PIL import Image

pdf = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = pymupdf.open(pdf)
out = r"D:\Downloads\missmrHr\contest\assets"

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
    return im.convert("RGBA")

for xref, name in [(1021,"journey-hyderabad.webp"), (1026,"journey-goa.webp"), (1029,"journey-goa2.webp")]:
    im = rgba(xref)
    # crop away the black frame that the raw asset includes at the very edge
    im = im.crop((6, 6, im.width-6, im.height-6))
    im.save(os.path.join(out, name), "WEBP", quality=90, method=6)
    print(name, im.size, round(os.path.getsize(os.path.join(out,name))/1024), "KB")
