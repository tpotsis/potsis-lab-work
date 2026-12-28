#!/bin/bash
# Build all 9 documents; in 01 and 03 only {.mark .new} changes are yellow. Usage: build_full.sh TAG
set -e; D=/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/cfi/Draft; T=$1
export PATH=/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/cfi/bin:$PATH
rm -rf $D/tmp_$T $D/out/$T; mkdir -p $D/tmp_$T $D/out/$T; cp -r $D/_build/* $D/tmp_$T/
python3 -c "
import re
for f in ['$D/tmp_$T/03_Assessment_Criteria.md','$D/tmp_$T/01_Project_Summary.md']:
    s=open(f).read(); s=re.sub(r'\[([^\[\]]*)\]\{\.mark\}',r'\1',s).replace('{.mark .new}','{.mark}'); open(f,'w').write(s)"
(cd $D/tmp_$T && python3 build_docx.py . $D/out/$T >/dev/null)
cd $D/out/$T; for f in *.docx; do mv $f ${f%.docx}_$T.docx; done
python3 $D/../tools/hl_table_cell.py 03_Assessment_Criteria_$T.docx 1 '2b Smoke generator' '2c Helium system'
rm -rf $D/tmp_$T
