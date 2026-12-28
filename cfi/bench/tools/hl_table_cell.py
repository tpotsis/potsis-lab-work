"""Highlight cell N of the table row whose text contains NAME. Usage: hl_table_cell.py DOCX N NAME [NAME...]"""
import zipfile,re,shutil,sys
src=sys.argv[1]; n=int(sys.argv[2]); names=sys.argv[3:]
z=zipfile.ZipFile(src); d=z.read('word/document.xml').decode()
HL='<w:highlight w:val="yellow"/>'
def addhl(m):
    r=m.group(0)
    return r.replace('<w:rPr>','<w:rPr>'+HL,1) if '<w:rPr>' in r else r.replace('<w:r>','<w:r><w:rPr>'+HL+'</w:rPr>',1)
for name in names:
    rows=[r for r in re.findall(r'<w:tr[ >].*?</w:tr>',d,re.S) if name in re.sub(r'<[^>]+>','',r)]
    assert len(rows)==1,name
    c=re.findall(r'<w:tc>.*?</w:tc>',rows[0],re.S)[n]
    d=d.replace(rows[0],rows[0].replace(c,re.sub(r'<w:r>.*?</w:r>',addhl,c,flags=re.S),1))
with zipfile.ZipFile(src+'.tmp','w',zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist(): o.writestr(i, d.encode() if i.filename=='word/document.xml' else z.read(i.filename))
shutil.move(src+'.tmp',src)
