import pymupdf
pdf = r"D:\Downloads\National HR Excellence Brochure Updated.pdf"
doc = pymupdf.open(pdf)
for x in [852, 872, 873, 881, 900, 907, 1018, 1021, 1026, 1029, 1293]:
    try:
        info = doc.extract_image(x)
        print(x, {k: info[k] for k in info if k not in ('image',)})
    except Exception as e:
        print(x, "ERR", e)
