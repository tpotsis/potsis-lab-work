#!/bin/bash
# Build 01 and 03 with only the {.mark .new} changes highlighted. Usage: build_new_marks.sh TAG
set -e; D=/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/cfi/Draft; T=$1
export PATH=/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/cfi/bin:$PATH
rm -rf $D/tmp_$T $D/out/$T; mkdir -p $D/tmp_$T $D/out/$T; cp -r $D/_build/* $D/tmp_$T/
python3 -c "
import re
for f in ['$D/tmp_$T/03_Assessment_Criteria.md','$D/tmp_$T/01_Project_Summary.md']:
    s=open(f).read(); s=re.sub(r'\[([^\[\]]*)\]\{\.mark\}',r'\1',s).replace('{.mark .new}','{.mark}'); open(f,'w').write(s)"
(cd $D/tmp_$T && python3 build_docx.py . $D/out/$T >/dev/null)
cd $D/out/$T; rm -f 0[2456789]*.docx
mv 03_Assessment_Criteria.docx 03_Assessment_Criteria_${T}_changes.docx; mv 01_Project_Summary.docx 01_Project_Summary_${T}_changes.docx
python3 $D/../tools/hl_table_cell.py 03_Assessment_Criteria_${T}_changes.docx 1 '2b Smoke generator' '2c Helium system'
rm -rf $D/tmp_$T
