import sys,re
import mz3; from mz3 import *
A=dict(F); F.clear()
from mam import main
P=[]
for _,s in A['00b01d88'][:6]:
    for r in ('if (s < n * 2) { TRAP; s = n * 2; } return fn_00b32654(c->b, s);',):
        s2=re.sub(r'if \(!?\(?s [<>]=? n \* 2\)?\) TRAP;.*return fn_00b32654\(.*\); }',r+' }',s); P.append(s2.split('\n// as')[0].split('nop\\n");\n')[-1])
C('00b01d88','P1Cjjj',*[p.replace('#include "wkc2.h"\n','') for p in P])
P=[]
for _,s in A['00b02e4c']:
  for ty in ('void* b','int b','unsigned char* b'):
    s2=s.split('\n// as')[0].replace('#include "wkc2.h"\n','').replace('struct Xx { u32 a, b; }','struct Xx { u32 a; %s; }'%ty); P.append(s2)
C('00b02e4c','P1CP2TtPK2Xx',*P)
if __name__=='__main__': main()
