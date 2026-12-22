import pathlib as p,subprocess as sp,re,zipfile,xml.etree.ElementTree as ET,difflib
for f in sorted(p.Path('Draft').glob('0*.docx')):
 if '_v1' in f.name:continue
 n=f.name[:2]
 s=next(p.Path('Draft/_build').glob(n+'*.md'),None)
 def read(path):
  a=sp.check_output(['pandoc','--wrap=none','-t','plain',path]).decode()
  p.Path(n+path.suffix+'.txt').write_text(a)
  return a
 a=read(f)
 b=read(s) if s else ''
 def norm(x):return re.findall(r'\w+',x.lower())
 d=difflib.SequenceMatcher(None,norm(b),norm(a),autojunk=False)
 z=zipfile.ZipFile(f)
 print(f.name,len(a.split()),len(a.strip()),round(d.ratio(),4),re.findall('<Pages>(.*?)</Pages>',z.read('docProps/app.xml').decode()) if 'docProps/app.xml' in z.namelist() else '')
 w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
 t='\n'.join(''.join(x.text or '' for x in y.iter(w+'t')) for y in ET.fromstring(z.read('word/document.xml')).iter(w+'p'))
 r=re.findall(r'\[([^\]]*)\]',t)
 print(len(r),r)
 if n=='03':
  h=p.Path('onboarding/previous_agent_handover.md').read_text().splitlines()
  for i in (734,761,813,846,848,914,927):
   x=norm(h[i-1]); print(i,len(x),difflib.SequenceMatcher(None,x,norm(t),autojunk=False).find_longest_match().size)
