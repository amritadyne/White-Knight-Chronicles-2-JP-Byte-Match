from hy5 import *
init('00f6ed18',b); 
s=rp((o,'struct V3 { hkV a[3]; };'),fa,fb)(b); O=O_(s); print(len(O), [x for x in O if x.startswith('bl')]); print(cnt(T_(),O)); raw(s,n=0,m=20)
import subprocess
open('build/try/zz.cpp','w').write(s); print(subprocess.run('python3 tools/try.py build/try/zz.cpp -O3 -fno-strict-aliasing -fno-exceptions 2>&1 | grep -v "^$" | cut -c1-200 | head',shell=True,capture_output=True,text=True).stdout)
k=[i for i,x in enumerate(O) if x.startswith('mtctr')][0]; print(' | '.join(O[k-6:k+60]))
