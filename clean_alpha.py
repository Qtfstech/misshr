from PIL import Image
import numpy as np, os

for name in ["mr.webp", "ms.webp"]:
    p = os.path.join(r"D:\Downloads\missmrHr\contest\assets", name)
    im = Image.open(p).convert("RGBA")
    a = np.array(im.getchannel("A"))
    print(name, im.size, "alpha<32:", int((a < 32).sum()), "partial:", int(((a >= 32) & (a < 200)).sum()), "opaque:", int((a >= 200).sum()))
    # knock out faint background haze while keeping the subject edges
    a2 = np.where(a < 40, 0, np.where(a < 90, ((a - 40) * 255 / 50).astype(np.uint8), a))
    im.putalpha(Image.fromarray(a2.astype(np.uint8)))
    bbox = im.getchannel("A").getbbox()
    if bbox:
        im = im.crop((max(0,bbox[0]-4), max(0,bbox[1]-4), min(im.width,bbox[2]+4), min(im.height,bbox[3]+4)))
    im.save(p, "WEBP", quality=90, method=6)
    print(" ->", im.size, round(os.path.getsize(p)/1024), "KB")
