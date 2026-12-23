from h33 import *
t=open(os.environ['S']+'/ok2/00410238.cpp').read()
for a,o in ((0x410328,2944),(0x410418,3024),(0x410508,2912)):
    go(a,{'x':t.replace('00410238','%08x'%a).replace('764',str((o)//4))},1)
import h48
open('build/try/ke/ff.cpp','w').write(h48.T['ptrra'])
