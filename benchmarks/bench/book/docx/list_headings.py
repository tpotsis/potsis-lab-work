import sys, zipfile, re
x = zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
body = x[x.index('<w:body>'):]
paras = re.findall(r'<w:p[ >].*?</w:p>', body, flags=re.S)
for i,p in enumerate(paras):
    m = re.search(r'<w:pStyle w:val="([^"]+)"', p)
    s = m.group(1) if m else ''
    if re.match(r'(Heading|heading|Title|[0-9])', s) or 'Heading' in s:
        t = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p))
        print(i, s, '|', t[:90])
print('paras', len(paras))
