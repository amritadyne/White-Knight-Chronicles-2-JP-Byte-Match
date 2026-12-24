import sys,os,itertools,re
import ni3; from ni3 import *
from ni2 import f1
F.clear(); import ni2; F.clear()
from mam import main
C('00b82aa4','v',*ni2.P[24:25]); z=body(F['00b82aa4'][0][1]); F.clear()
assert f1[0] in z
P=[z.replace(f1[0],e) for e in E]
P+=[p.replace('const u32 v_f','u32 lo = t->loc + 1; const u32 v_f').replace('(t->loc + 1)','lo') for p in P[:360]]
C('00b82aa4','v',*P)
if __name__=='__main__': main()
