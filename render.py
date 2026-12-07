import pymupdf, os
pdf = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = pymupdf.open(pdf)
os.makedirs(r"D:\Downloads\missmrHr\pages", exist_ok=True)
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=110)
    pix.save(rf"D:\Downloads\missmrHr\pages\p{i+1}.png")
print("saved", len(doc))
