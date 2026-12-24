import mq6; from mq6 import Q3,FI,h
from mab import *
F.clear()
from mam import main
import itertools as it
hh=h.replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)
P=[];R=[]
for i,(mf,sf) in enumerate((('if (b) fn_0105b1c8(this); b = false;','if (b) sc3(h, 91); b = false;'),('fin(); ini();','fin(); ini();'),('if (b) { fn_0105b1c8(this); b = false; }','if (b) { sc3(h, 91); b = false; }'))):
 M='struct My { u64 x[3]; bool b; void ini() { b = false; } void fin() { if (b) fn_0105b1c8(this); } void fi() { %s } ~My() { %s } };\n'%(mf,mf)
 S_='struct Sy { u32 h; bool b; void ini() { b = false; } void fin() { if (b) sc3(h, 91); } void fi() { %s } ~Sy() { %s } };\n'%(sf,sf)
 for cf in ('if (b) fn_0105af48(c); b = false;','if (b) { fn_0105af48(c); b = false; }'):
  C_='struct Cw { bool b; int c[2]; void fi() { %s } ~Cw() { %s } };\n'%(cf,cf)
  for b in ('q->~Q();','q->c1.fi(); q->m2.fi(); q->m.fi();'):
   P.append(hh+M+C_+'struct Q { int a, b, c, d; My m; My m2; Cw c1; int cnt; };\nvoid f(Q* q) { %s }'%b)
   P.append(hh+M+C_+'struct Li { int a, b, c, d; }; struct Q : Li { My m; My m2; Cw c1; int cnt; };\nvoid f(Q* q) { %s }'%b)
   P.append(hh+M+C_+'struct Li { int a, b, c, d; My m; }; struct Q : Li { My m2; Cw c1; int cnt; };\nvoid f(Q* q) { %s }'%b)
 for o in it.permutations(('a = 0;','b = 0;','c = 0;')):
  o=' '.join(o)
  for ty in ('int a, b, c;','int* a; int b, c;'):
   R+=[hh+M+S_+z.replace('OO',o).replace('int a, b, c;',ty) for z in ('struct T { int a, b, c; Sy s; My m; ~T() { OO } };\nvoid f(T* t) { t->~T(); }','struct T { int a, b, c; Sy s; My m; void fi() { OO m.fi(); s.fi(); } };\nvoid f(T* t) { t->fi(); }','struct T { int a, b, c; Sy s; My m; void clr() { OO } void fi() { clr(); m.fi(); s.fi(); } };\nvoid f(T* t) { t->fi(); }','struct T { int a, b, c; Sy s; My m; void fi() { m.fi(); OO s.fi(); } };\nvoid f(T* t) { t->fi(); }','struct T { int a, b, c; Sy s; My m; void fi() { My* q = &m; bool k = q->b; OO m.fi(); s.fi(); } };\nvoid f(T* t) { t->fi(); }','struct Ba { int a, b, c; void clr() { OO } }; struct T : Ba { Sy s; My m; void fi() { clr(); m.~My(); s.~Sy(); } };\nvoid f(T* t) { t->fi(); }','struct T { int a, b, c; Sy s; My m; void fi() { s.fi(); } void go() { OO m.fi(); fi(); } };\nvoid f(T* t) { t->go(); }')]
C('00b38640','P1Q',*P)
C('00b38774','P1T',*R)
if __name__=='__main__': main()
