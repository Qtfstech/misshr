import fitz, os, json

pdf_path = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = fitz.open(pdf_path)
print("PAGES:", len(doc))

out = []
for i, page in enumerate(doc):
    w, h = page.rect.width, page.rect.height
    txt = page.get_text("text")
    out.append(f"\n===== PAGE {i+1} ({w:.0f}x{h:.0f}) =====\n{txt}")
    imgs = page.get_images(full=True)
    print(f"page {i+1}: {w:.0f}x{h:.0f}, images={len(imgs)}, chars={len(txt)}")

with open(r"D:\Downloads\missmrHr\brochure_text.txt", "w", encoding="utf-8") as f:
    f.write("".join(out))
print("done")
