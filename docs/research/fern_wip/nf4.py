import sys,os,itertools
import nb7; from nb7 import *
F.clear()
from mam import main
P=[]
D='extern "C" { void fn_00b82604(); void fn_00b82608(); void fn_00b826fc(); void fn_00b82818(); void fn_00b8290c(); void fn_00b829c0(); void fn_00b82aa4(); }\ntypedef void (*Fn)();\nstruct O { u32 z[35]; u32 w140, z1, w148; };\nstruct Gg { u32 z[2]; u32 a; O* b; u32 c; }; extern Gg g __asm__("lbl_G");\n'
L6='fn_00b82604, fn_00b82608, fn_00b826fc, fn_00b82818, fn_00b8290c, fn_00b829c0'
for st in ('g.a = o->w148; g.c = o->w140; g.b = o;','u32 a = o->w148; u32 c = o->w140; g.a = a; g.c = c; g.b = o;','Gg* q = &g; q->a = o->w148; q->c = o->w140; q->b = o;','g.a = o->w148; g.b = o; g.c = o->w140;','g.b = o; g.a = o->w148; g.c = o->w140;','g.b = o; g.c = o->w140; g.a = o->w148;'):
 for tb_ in ('static const Fn tb[] = { %s };\n'%L6,'static Fn const tb[6] = { %s };\n'%L6):
  for lp in ('for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();','for (u32 i = 0; i < 6; i++) { Fn f = tb[i]; if (f != fn_00b82aa4) f(); }','for (const Fn* p = tb; p != tb + 6; ++p) if (*p != fn_00b82aa4) (*p)();'):
   P.append(SA+D+tb_+'void f(O* o) { %s %s }'%(st,lp))
 cl='static inline void cl(Fn f) { if (f != fn_00b82aa4) f(); }\n'
 P.append(SA+D+cl+'void f(O* o) { %s %s }'%(st,' '.join('cl(%s);'%x for x in L6.split(', '))))
 P.append(SA+D+cl.replace('fn_00b82aa4)','e)').replace('Fn f)','Fn f, Fn e)')+'void f(O* o) { %s Fn e = fn_00b82aa4; %s }'%(st,' '.join('cl(%s, e);'%x for x in L6.split(', '))))
C('00b82c60','P1O',*P)
if __name__=='__main__': main()
