import docx,sys
d=docx.Document(sys.argv[1])
for i,p in enumerate(d.paragraphs):
    t=p.text.strip()
    has_img = bool(p._p.xpath('.//w:drawing'))
    if not t and not has_img: continue
    s=p.style.name
    print(f"{i}\t[{s}]{'[IMG]' if has_img else ''}\t{t}")
print("TABLES",len(d.tables))
