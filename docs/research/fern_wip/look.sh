# look.sh A:B ... : normalised diff of target A against matched B, and B's source without suffixes
for p in "$@"; do a=${p%%:*}; b=${p##*:}; python3 $S/dd.py $a $b | cut -c1-${DW:-700}; python3 -c "
from nb import *
import re
try:
    f,s=src('$b')
except Exception:
    import subprocess
    r=subprocess.run(['grep','-rlE','fn_$b\\\\(.*\\\\{','/home/user/land/src'],capture_output=True,text=True).stdout.split(); f=r[0]; s=open(f).read()
i=s.find('fn_$b('); 
if '// as' in s: L=[l for l in s.split('\n') if l]; print(f.split('/')[-1], re.sub(r'_00[0-9a-f]{6}\b','','\n'.join(L[-4:]))[-${SW:-1300}:])
else:
    j=[m.start() for m in re.finditer(r'(?m)^\w[^\n;]*fn_$b\([^;]*\{',s)][-1]; print(f.split('/')[-1], s[max(0,j-350):j+650])
"; done
