import pymupdf
pdf = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = pymupdf.open(pdf)
for pno in [0,1,2,6,9]:
    page = doc[pno]
    print("=== page", pno+1)
    for img in page.get_images(full=True):
        xref = img[0]
        d = doc.extract_image(xref)
        print(xref, d["width"], d["height"], d["ext"], len(d["image"])//1024, "KB")
