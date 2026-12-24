import sys,os,itertools
import nf4; from nf4 import *
F.clear()
from mam import main
P=[]
st=[]
for p in itertools.permutations(('g.a = o->w148;','g.b = o;','g.c = o->w140;')): st.append(' '.join(p))
for p in itertools.permutations(('g.a = a;','g.b = o;','g.c = c;')):
  for l in ('u32 a = o->w148; u32 c = o->w140;','u32 c = o->w140; u32 a = o->w148;'): st.append(l+' '+' '.join(p))
 
for s in st:
 for gd in (D,D.replace('extern Gg g','Gg g'),D.replace('u32 a; O* b; u32 c;','O* a_; O* b; u32 c;').replace('O* a_','u32 a'),):
  for tb_ in ('static const Fn tb[] = { %s };\n'%L6,):
   for lp in ('for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();','for (const Fn* p = tb; p != tb + 6; ++p) if (*p != fn_00b82aa4) (*p)();','if (fn_00b82604 != fn_00b82aa4) { Fn x = tb[0]; x(); } for (int i = 1; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();'):
    P.append(SA+gd+tb_+'void f(O* o) { %s %s }'%(s,lp))
    if 'extern Gg' in gd: P.append(SA+gd+tb_+'static inline void go() { %s }\nstatic inline void set(O* o) { %s }\nvoid f(O* o) { set(o); go(); }'%(lp,s))
C('00b82c60','P1O',*dict.fromkeys(P))
if __name__=='__main__': main()
