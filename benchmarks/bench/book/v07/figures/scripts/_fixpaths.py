"""One-off: point the v06 scripts copied into v07 at the local mirror paths."""
import glob
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in glob.glob('*.py'):
    if f.startswith('_'):
        continue
    s = open(f).read()
    o = s
    s = s.replace('/scratch/potsis/potsis-lab/benchmarks/', '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/')
    s = s.replace('"../../../benchmarks/06_montreal', '"../../../../benchmarks/06_montreal')
    if s != o:
        open(f, 'w').write(s)
        print('fixed', f)
