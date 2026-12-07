import pymupdf, os, hashlib
from PIL import Image, ImageDraw, ImageFont
pdf = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = pymupdf.open(pdf)
outdir = r"D:\Downloads\missmrHr\assets\raw"
os.makedirs(outdir, exist_ok=True)
seen = {}
items = []
for pno in range(len(doc)):
    page = doc[pno]
    for img in page.get_images(full=True):
        xref = img[0]
        try:
            d = doc.extract_image(xref)
        except Exception:
            continue
        data = d["image"]
        h = hashlib.md5(data).hexdigest()
        if h in seen: continue
        seen[h] = xref
        if len(data) < 40000: continue
        ext = d["ext"]
        name = f"p{pno+1}_x{xref}_{d['width']}x{d['height']}.{ext}"
        with open(os.path.join(outdir, name), "wb") as f:
            f.write(data)
        items.append((name, d["width"], d["height"]))
print(len(items))
# contact sheet
thumbs = []
for name,w,h in items:
    p = os.path.join(outdir,name)
    try:
        im = Image.open(p).convert("RGBA")
        bg = Image.new("RGBA", im.size, (235,235,235,255))
        bg.alpha_composite(im)
        im = bg.convert("RGB")
        im.thumbnail((220,160))
        thumbs.append((name, im))
    except Exception as e:
        print("skip", name, e)
cols=6
cw,ch=230,200
rows=(len(thumbs)+cols-1)//cols
sheet=Image.new("RGB",(cols*cw,rows*ch),(255,255,255))
d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate(thumbs):
    x=(i%cols)*cw; y=(i//cols)*ch
    sheet.paste(im,(x+5,y+5))
    d.text((x+5,y+170), name.replace('.png','')[:34], fill=(0,0,0))
sheet.save(r"D:\Downloads\missmrHr\assets\contact.png")
print("sheet saved", sheet.size)
