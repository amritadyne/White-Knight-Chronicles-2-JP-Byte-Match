import sys,os,itertools
import nf5; from nf5 import *
st2=list(dict.fromkeys(st))
F.clear()
from mam import main
P=[]
tb_='static const Fn tb[] = { %s };\n'%L6
lps=['for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();','for (const Fn* p = tb; p != tb + 6; ++p) if (*p != fn_00b82aa4) (*p)();','for (int i = 0; i < 6; ++i) { if (tb[i] == fn_00b82aa4) continue; tb[i](); }','const Fn* p = tb; for (int i = 0; i < 6; i++, p++) if (*p != fn_00b82aa4) (*p)();']
for s in st2:
 for bt in ('O* b;','u32 b;','const void* b;'):
  for sg in ('O* o','O& o'):
   d=D.replace('O* b;',bt); x=s
   if bt=='u32 b;': x=x.replace('g.b = o;','g.b = (u32)o;')
   if sg=='O& o': x=x.replace('o->','o.').replace('= o;','= &o;').replace(')o;',')&o;')
   for lp in lps:
    P.append((sg,SA+d+tb_+'void f(%s) { %s %s }'%(sg,x,lp)))
C('00b82c60','P1O',*[b for a,b in P if a=='O* o']); C('00b82c60','R1O',*[b for a,b in P if a!='O* o'])
if __name__=='__main__': main()
